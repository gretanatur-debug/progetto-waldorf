from fastapi import FastAPI, APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import Response, StreamingResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
import base64
import io
import asyncio
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone

from scenes_data import SCENES, get_scene, DEFAULT_SEASON, VALID_SEASONS, SEASON_LABEL
from scene_outlines import get_outline_svg

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Storage for AI watercolor images
WATERCOLOR_DIR = ROOT_DIR / "static" / "watercolors"
WATERCOLOR_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Waldorf Water Cycle Coloring Book")
api_router = APIRouter(prefix="/api")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# =============== Models ===============
class SceneOut(BaseModel):
    id: str
    order: int
    title_it: str
    title_en: str
    poem_it: str
    poem_en: str
    has_watercolor: bool
    default_season: str


class GalleryItemCreate(BaseModel):
    scene_id: str
    child_name: str = Field(default="", max_length=40)
    image_data: str  # base64 PNG
    season: Optional[str] = None  # spring|summer|autumn|winter|None


class GalleryItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    scene_id: str
    scene_title_it: str
    scene_title_en: str
    child_name: str
    image_data: str
    created_at: str
    season: Optional[str] = None


# =============== Routes ===============
@api_router.get("/")
async def root():
    return {"message": "Waldorf Water Cycle API", "scenes": len(SCENES)}


@api_router.get("/scenes", response_model=List[SceneOut])
async def list_scenes():
    out = []
    for s in SCENES:
        wc_path = WATERCOLOR_DIR / f"{s['id']}.png"
        out.append(SceneOut(
            id=s["id"],
            order=s["order"],
            title_it=s["title_it"],
            title_en=s["title_en"],
            poem_it=s["poem_it"],
            poem_en=s["poem_en"],
            has_watercolor=wc_path.exists(),
            default_season=DEFAULT_SEASON.get(s["id"], "spring"),
        ))
    return out


@api_router.get("/scenes/{scene_id}/outline")
async def get_outline(scene_id: str):
    svg = get_outline_svg(scene_id)
    if not svg:
        raise HTTPException(status_code=404, detail="Scene not found")
    return Response(content=svg, media_type="image/svg+xml", headers={"Cache-Control": "public, max-age=3600"})


@api_router.get("/scenes/{scene_id}/watercolor")
async def get_watercolor(scene_id: str):
    scene = get_scene(scene_id)
    if not scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    wc_path = WATERCOLOR_DIR / f"{scene_id}.png"
    if not wc_path.exists():
        raise HTTPException(status_code=404, detail="Watercolor not yet generated")
    return Response(content=wc_path.read_bytes(), media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})


async def _generate_watercolor_task(scene_id: str):
    """Background task: generate AI watercolor for a scene."""
    scene = get_scene(scene_id)
    if not scene:
        return
    try:
        from emergentintegrations.llm.chat import LlmChat, UserMessage

        api_key = os.getenv("EMERGENT_LLM_KEY")
        if not api_key:
            logger.error("EMERGENT_LLM_KEY missing")
            return
        chat = LlmChat(
            api_key=api_key,
            session_id=f"waldorf-{scene_id}-{uuid.uuid4().hex[:6]}",
            system_message="You are an illustrator generating soft watercolor children's book images.",
        )
        chat.with_model("gemini", "gemini-3.1-flash-image-preview").with_params(modalities=["image", "text"])
        msg = UserMessage(text=scene["ai_prompt"])
        text, images = await chat.send_message_multimodal_response(msg)
        if not images:
            logger.warning(f"No image returned for {scene_id}: {text[:60] if text else ''}")
            return
        img_bytes = base64.b64decode(images[0]["data"])
        out_path = WATERCOLOR_DIR / f"{scene_id}.png"
        out_path.write_bytes(img_bytes)
        logger.info(f"Saved watercolor for {scene_id}")
    except Exception as e:
        logger.error(f"Watercolor gen failed for {scene_id}: {e}")


@api_router.post("/scenes/{scene_id}/generate-watercolor")
async def request_watercolor(scene_id: str, background: BackgroundTasks):
    scene = get_scene(scene_id)
    if not scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    wc_path = WATERCOLOR_DIR / f"{scene_id}.png"
    if wc_path.exists():
        return {"status": "ready", "scene_id": scene_id}
    background.add_task(_generate_watercolor_task, scene_id)
    return {"status": "generating", "scene_id": scene_id}


# =============== Gallery ===============
@api_router.post("/gallery", response_model=GalleryItem)
async def save_artwork(item: GalleryItemCreate):
    scene = get_scene(item.scene_id)
    if not scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    # Validate image_data starts with PNG-ish data url
    if not item.image_data or len(item.image_data) < 50:
        raise HTTPException(status_code=400, detail="Invalid image data")

    season = item.season if item.season in VALID_SEASONS else None

    doc = {
        "id": str(uuid.uuid4()),
        "scene_id": item.scene_id,
        "scene_title_it": scene["title_it"],
        "scene_title_en": scene["title_en"],
        "child_name": item.child_name.strip()[:40],
        "image_data": item.image_data,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "season": season,
    }
    await db.gallery.insert_one(doc)
    doc.pop("_id", None)
    return GalleryItem(**doc)


@api_router.get("/gallery", response_model=List[GalleryItem])
async def list_gallery():
    items = await db.gallery.find({}, {"_id": 0}).sort("created_at", -1).to_list(200)
    return [GalleryItem(**it) for it in items]


@api_router.delete("/gallery/{item_id}")
async def delete_artwork(item_id: str):
    res = await db.gallery.delete_one({"id": item_id})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Not found")
    return {"deleted": True}


# =============== Seasonal Diary ===============
class SeasonGroup(BaseModel):
    season: str
    label_it: str
    label_en: str
    items: List[GalleryItem]


@api_router.get("/seasonal-diary", response_model=List[SeasonGroup])
async def seasonal_diary():
    items = await db.gallery.find({}, {"_id": 0}).sort("created_at", 1).to_list(500)
    groups = {s: [] for s in VALID_SEASONS}
    for it in items:
        s = it.get("season")
        if s in groups:
            groups[s].append(GalleryItem(**it))
    return [
        SeasonGroup(
            season=s,
            label_it=SEASON_LABEL[s]["it"],
            label_en=SEASON_LABEL[s]["en"],
            items=groups[s],
        )
        for s in VALID_SEASONS
    ]


def _build_diary_pdf(items_by_season: dict, lang: str) -> bytes:
    """Genera il PDF ricordo annuale con i disegni dei bambini, raggruppati per stagione."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.pdfgen import canvas as pdfcanvas
    from reportlab.lib.colors import HexColor
    from reportlab.lib.utils import ImageReader

    buf = io.BytesIO()
    c = pdfcanvas.Canvas(buf, pagesize=A4)
    page_w, page_h = A4

    # Cover
    c.setFillColor(HexColor("#FDFBF7"))
    c.rect(0, 0, page_w, page_h, fill=1, stroke=0)
    c.setFillColor(HexColor("#4A3F35"))
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(
        page_w / 2,
        page_h - 6 * cm,
        "Il mio Diario Stagionale" if lang == "it" else "My Seasonal Diary",
    )
    c.setFont("Helvetica-Oblique", 13)
    c.drawCentredString(
        page_w / 2,
        page_h - 7.5 * cm,
        "Un anno con il ciclo dell'acqua" if lang == "it" else "A year with the water cycle",
    )
    year = datetime.now(timezone.utc).year
    c.setFont("Helvetica", 11)
    c.drawCentredString(page_w / 2, page_h - 9 * cm, str(year))
    c.showPage()

    season_order = ["spring", "summer", "autumn", "winter"]
    season_emojis = {"spring": "✿", "summer": "☀", "autumn": "✦", "winter": "❄"}

    for season in season_order:
        items = items_by_season.get(season, [])
        # Section title page
        c.setFillColor(HexColor("#FDFBF7"))
        c.rect(0, 0, page_w, page_h, fill=1, stroke=0)
        c.setFillColor(HexColor("#4A3F35"))
        c.setFont("Helvetica-Bold", 28)
        title = SEASON_LABEL[season]["it"] if lang == "it" else SEASON_LABEL[season]["en"]
        c.drawCentredString(page_w / 2, page_h / 2 + 1 * cm, f"{season_emojis[season]} {title}")
        c.setFont("Helvetica", 12)
        c.setFillColor(HexColor("#8A7969"))
        count_label = (
            f"{len(items)} disegno" if lang == "it" and len(items) == 1
            else f"{len(items)} disegni" if lang == "it"
            else f"{len(items)} drawing" if len(items) == 1
            else f"{len(items)} drawings"
        )
        c.drawCentredString(page_w / 2, page_h / 2 - 1 * cm, count_label)
        c.showPage()

        # Image pages — 2 per page
        for idx in range(0, len(items), 2):
            c.setFillColor(HexColor("#FDFBF7"))
            c.rect(0, 0, page_w, page_h, fill=1, stroke=0)
            c.setFillColor(HexColor("#4A3F35"))
            c.setFont("Helvetica-Bold", 14)
            c.drawString(2 * cm, page_h - 1.8 * cm, f"{title}")

            slots = items[idx:idx + 2]
            for slot_idx, it in enumerate(slots):
                # Decode base64 PNG
                data = it.get("image_data", "")
                if "," in data:
                    data = data.split(",", 1)[1]
                try:
                    img_bytes = base64.b64decode(data)
                    img_reader = ImageReader(io.BytesIO(img_bytes))
                except Exception:
                    continue

                # Layout: each slot is page_w-4cm wide, ~12cm tall
                slot_h = 12 * cm
                slot_w = page_w - 4 * cm
                top = page_h - 3 * cm - slot_idx * (slot_h + 2 * cm)
                y = top - slot_h
                # Soft frame
                c.setStrokeColor(HexColor("#E6D8C8"))
                c.setLineWidth(1)
                c.roundRect(2 * cm, y, slot_w, slot_h, 12, stroke=1, fill=0)
                c.drawImage(
                    img_reader,
                    2 * cm + 6,
                    y + 1.2 * cm,
                    width=slot_w - 12,
                    height=slot_h - 1.8 * cm,
                    preserveAspectRatio=True,
                    mask="auto",
                )
                # Caption
                c.setFont("Helvetica-Oblique", 10)
                c.setFillColor(HexColor("#5C4F44"))
                scene_title = it.get("scene_title_it") if lang == "it" else it.get("scene_title_en")
                child = it.get("child_name") or ""
                caption = f"{scene_title}" + (f"  ·  {child}" if child else "")
                c.drawString(2.4 * cm, y + 0.4 * cm, caption)

            c.showPage()

    c.save()
    return buf.getvalue()


@api_router.get("/seasonal-diary/pdf")
async def seasonal_diary_pdf(lang: str = "it"):
    if lang not in ("it", "en"):
        lang = "it"
    items = await db.gallery.find({}, {"_id": 0}).sort("created_at", 1).to_list(500)
    grouped = {s: [] for s in VALID_SEASONS}
    for it in items:
        s = it.get("season")
        if s in grouped:
            grouped[s].append(it)
    pdf_bytes = await asyncio.to_thread(_build_diary_pdf, grouped, lang)
    fname = "diario-stagionale.pdf" if lang == "it" else "seasonal-diary.pdf"
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


# =============== PDF ===============
def _build_pdf_bytes(lang: str = "it") -> bytes:
    """Build the printable coloring book PDF using reportlab."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.pdfgen import canvas as pdfcanvas
    from reportlab.graphics import renderPDF
    from reportlab.lib.colors import HexColor
    from svglib.svglib import svg2rlg
    import tempfile

    buf = io.BytesIO()
    c = pdfcanvas.Canvas(buf, pagesize=A4)
    page_w, page_h = A4

    # Cover page
    c.setFillColor(HexColor("#FDFBF7"))
    c.rect(0, 0, page_w, page_h, fill=1, stroke=0)
    c.setFillColor(HexColor("#4A3F35"))
    c.setFont("Helvetica-Bold", 26)
    title = "Il Ciclo dell'Acqua" if lang == "it" else "The Water Cycle"
    subtitle = "Libretto da Colorare Waldorf" if lang == "it" else "A Waldorf Coloring Book"
    c.drawCentredString(page_w / 2, page_h - 6 * cm, title)
    c.setFont("Helvetica", 14)
    c.drawCentredString(page_w / 2, page_h - 7.5 * cm, subtitle)
    c.setFont("Helvetica-Oblique", 11)
    c.drawCentredString(page_w / 2, page_h - 9 * cm, "Per bambini 4-8 anni" if lang == "it" else "For ages 4-8")
    c.setFont("Helvetica", 10)
    c.drawCentredString(page_w / 2, 3 * cm, "12 scene · poesie · stagioni" if lang == "it" else "12 scenes · poems · seasons")
    c.showPage()

    # Try svglib for SVG embedding; fallback to text-only pages
    have_svglib = True
    try:
        from svglib.svglib import svg2rlg  # noqa
    except Exception:
        have_svglib = False

    for s in SCENES:
        # Title
        c.setFillColor(HexColor("#FDFBF7"))
        c.rect(0, 0, page_w, page_h, fill=1, stroke=0)
        c.setFillColor(HexColor("#4A3F35"))
        c.setFont("Helvetica-Bold", 18)
        title = s["title_it"] if lang == "it" else s["title_en"]
        c.drawCentredString(page_w / 2, page_h - 2.2 * cm, f"{s['order']}. {title}")

        # Outline image
        svg = get_outline_svg(s["id"])
        if svg and have_svglib:
            with tempfile.NamedTemporaryFile(mode="w", suffix=".svg", delete=False) as tf:
                tf.write(svg)
                svg_path = tf.name
            try:
                drawing = svg2rlg(svg_path)
                if drawing is not None:
                    # Fit drawing into a 16cm x 12cm box centered horizontally
                    target_w, target_h = 16 * cm, 12 * cm
                    sx = target_w / drawing.width
                    sy = target_h / drawing.height
                    sc = min(sx, sy)
                    drawing.scale(sc, sc)
                    drawing.width *= sc
                    drawing.height *= sc
                    x = (page_w - drawing.width) / 2
                    y = page_h - 4 * cm - drawing.height
                    renderPDF.draw(drawing, c, x, y)
            finally:
                try:
                    os.unlink(svg_path)
                except Exception:
                    pass

        # Poem
        poem = s["poem_it"] if lang == "it" else s["poem_en"]
        c.setFont("Helvetica-Oblique", 12)
        c.setFillColor(HexColor("#5C4F44"))
        text_obj = c.beginText()
        text_obj.setTextOrigin(3 * cm, 5 * cm)
        text_obj.setLeading(18)
        for line in poem.split("\n"):
            text_obj.textLine(line)
        c.drawText(text_obj)

        c.showPage()

    c.save()
    return buf.getvalue()


@api_router.get("/pdf")
async def download_pdf(lang: str = "it"):
    if lang not in ("it", "en"):
        lang = "it"
    try:
        # svglib is optional; try install at runtime path
        try:
            import svglib  # noqa
        except ImportError:
            pass
        pdf_bytes = await asyncio.to_thread(_build_pdf_bytes, lang)
    except Exception as e:
        logger.exception("PDF build failed")
        raise HTTPException(status_code=500, detail=f"PDF build failed: {e}")

    fname = "ciclo-acqua-libretto.pdf" if lang == "it" else "water-cycle-coloring-book.pdf"
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


# =============== KDP Publishing ===============
@api_router.get("/kdp/interior")
async def kdp_interior(lang: str = "it"):
    """PDF interno KDP-ready 8.5x8.5\" con bleed, da caricare su KDP come 'Interior'."""
    from kdp_book import build_kdp_interior
    if lang not in ("it", "en"):
        lang = "it"
    try:
        pdf_bytes = await asyncio.to_thread(build_kdp_interior, lang)
    except Exception as e:
        logger.exception("KDP interior build failed")
        raise HTTPException(status_code=500, detail=f"KDP interior build failed: {e}")
    fname = (
        "kdp-ciclo-acqua-interior-IT.pdf" if lang == "it"
        else "kdp-water-cycle-interior-EN.pdf"
    )
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


@api_router.get("/kdp/seo-pack")
async def kdp_seo_pack():
    """Pacchetto SEO Amazon KDP (titolo, sottotitolo, keyword, descrizione IT+EN)."""
    path = ROOT_DIR / "static" / "marketing" / "kdp-seo-pack.md"
    if not path.exists():
        raise HTTPException(status_code=404, detail="SEO pack not found")
    return Response(
        content=path.read_bytes(),
        media_type="text/markdown; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="kdp-seo-pack.md"'},
    )


@api_router.get("/kdp/cover")
async def kdp_cover(lang: str = "it", pages: int = 0):
    from kdp_book import build_kdp_cover, kdp_interior_page_count
    if lang not in ("it", "en"):
        lang = "it"
    try:
        if pages <= 0:
            pages = await asyncio.to_thread(kdp_interior_page_count, lang)
        pdf_bytes = await asyncio.to_thread(build_kdp_cover, lang, max(24, min(pages, 828)))
    except Exception as e:
        logger.exception("KDP cover build failed")
        raise HTTPException(status_code=500, detail=f"KDP cover build failed: {e}")
    fname = (
        "kdp-ciclo-acqua-cover-IT.pdf" if lang == "it"
        else "kdp-water-cycle-cover-EN.pdf"
    )
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
