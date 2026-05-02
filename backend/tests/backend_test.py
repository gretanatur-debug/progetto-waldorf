"""
Backend tests for Waldorf Water Cycle Coloring Book API.
Covers: health, scenes listing, outline SVG, watercolor flow, gallery CRUD, PDF generation.
"""
import os
import base64
import pytest
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load REACT_APP_BACKEND_URL from frontend .env (public preview URL)
load_dotenv(Path(__file__).resolve().parents[2] / "frontend" / ".env")
BASE_URL = os.environ["REACT_APP_BACKEND_URL"].rstrip("/")
API = f"{BASE_URL}/api"

# Tiny valid PNG (1x1 transparent) base64 data URL
PNG_1x1 = (
    "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAA"
    "C0lEQVR42mNkAAIAAAoAAv/lxKUAAAAASUVORK5CYII="
)


@pytest.fixture(scope="module")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    yield s
    s.close()


# --- Health ---
class TestHealth:
    def test_root_returns_scenes_count(self, session):
        r = session.get(f"{API}/")
        assert r.status_code == 200
        data = r.json()
        assert data.get("message") == "Waldorf Water Cycle API"
        assert data.get("scenes") == 32


# --- Scenes listing ---
class TestScenes:
    def test_list_scenes_returns_32(self, session):
        r = session.get(f"{API}/scenes")
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) == 32
        first = data[0]
        for k in ("id", "order", "title_it", "title_en", "poem_it", "poem_en", "has_watercolor", "default_season"):
            assert k in first, f"missing key {k}"
        # default_season validity for every scene
        valid = {"spring", "summer", "autumn", "winter"}
        for s in data:
            assert s["default_season"] in valid, f"{s['id']} has invalid default_season {s['default_season']}"
        # spot check expected mapping
        mapping = {s["id"]: s["default_season"] for s in data}
        assert mapping["01-sun-sea"] == "summer"
        assert mapping["07-snow"] == "winter"
        assert mapping["03-rain"] == "autumn"
        assert mapping["02-clouds"] == "spring"
        # ordering preserved 1..32
        orders = [s["order"] for s in data]
        assert orders == sorted(orders)
        assert orders[0] == 1 and orders[-1] == 32
        # First scene id matches expected
        assert data[0]["id"] == "01-sun-sea"
        assert isinstance(first["has_watercolor"], bool)
        # New scenes (13..32) must be present with the expected ids
        ids = {s["id"] for s in data}
        expected_new = {
            "13-well", "14-mill", "15-waterfall", "16-droplet", "17-mirror-lake",
            "18-puddle", "19-shell", "20-paper-boat", "21-ducks", "22-swan",
            "23-dragonfly", "24-snail", "25-watering", "26-frost", "27-fog",
            "28-icicle", "29-bubbles", "30-sun-pond", "31-rain-tree", "32-water-flower",
        }
        missing = expected_new - ids
        assert not missing, f"Missing new scene ids: {missing}"

    def test_get_outline_valid_scene(self, session):
        r = session.get(f"{API}/scenes/01-sun-sea/outline")
        assert r.status_code == 200
        ct = r.headers.get("content-type", "")
        assert "image/svg+xml" in ct
        body = r.text
        assert body.lstrip().startswith("<")
        assert "<svg" in body

    def test_get_outline_invalid_scene_404(self, session):
        r = session.get(f"{API}/scenes/invalid-id/outline")
        assert r.status_code == 404

    def test_get_watercolor_not_generated_404(self, session):
        # Use a scene unlikely to have a watercolor yet (order 12)
        r = session.get(f"{API}/scenes/12-cycle/watercolor")
        # Either 404 (not yet generated) or 200 (already generated previously) — both acceptable
        assert r.status_code in (200, 404)
        if r.status_code == 200:
            assert "image/png" in r.headers.get("content-type", "")

    def test_get_watercolor_invalid_scene_404(self, session):
        r = session.get(f"{API}/scenes/nonexistent/watercolor")
        assert r.status_code == 404

    def test_request_watercolor_accepts_request(self, session):
        # Do not wait for completion; just verify endpoint returns generating/ready
        r = session.post(f"{API}/scenes/01-sun-sea/generate-watercolor")
        assert r.status_code == 200, r.text
        data = r.json()
        assert data.get("status") in ("generating", "ready")
        assert data.get("scene_id") == "01-sun-sea"

    def test_request_watercolor_invalid_scene_404(self, session):
        r = session.post(f"{API}/scenes/invalid-id/generate-watercolor")
        assert r.status_code == 404


# --- Gallery CRUD ---
class TestGallery:
    created_id = None

    def test_create_artwork(self, session):
        payload = {
            "scene_id": "01-sun-sea",
            "child_name": "TEST_Bambino",
            "image_data": PNG_1x1,
        }
        r = session.post(f"{API}/gallery", json=payload)
        assert r.status_code == 200, r.text
        data = r.json()
        assert "id" in data and isinstance(data["id"], str) and len(data["id"]) > 0
        assert data["scene_id"] == "01-sun-sea"
        assert data["scene_title_it"] == "Il Sole bacia il Mare"
        assert data["scene_title_en"] == "The Sun Kisses the Sea"
        assert data["child_name"] == "TEST_Bambino"
        assert data["image_data"].startswith("data:image/png;base64,")
        assert "created_at" in data
        TestGallery.created_id = data["id"]

    def test_create_artwork_invalid_scene(self, session):
        r = session.post(
            f"{API}/gallery",
            json={"scene_id": "nope", "child_name": "x", "image_data": PNG_1x1},
        )
        assert r.status_code == 404

    def test_create_artwork_invalid_image_data(self, session):
        r = session.post(
            f"{API}/gallery",
            json={"scene_id": "01-sun-sea", "child_name": "x", "image_data": "abc"},
        )
        assert r.status_code == 400

    def test_list_gallery_includes_created(self, session):
        assert TestGallery.created_id, "depends on test_create_artwork"
        r = session.get(f"{API}/gallery")
        assert r.status_code == 200
        items = r.json()
        assert isinstance(items, list)
        ids = [it["id"] for it in items]
        assert TestGallery.created_id in ids
        # Most recent first: created should be at index 0 (or near the top)
        assert items[0]["id"] == TestGallery.created_id

    def test_delete_artwork(self, session):
        assert TestGallery.created_id, "depends on test_create_artwork"
        r = session.delete(f"{API}/gallery/{TestGallery.created_id}")
        assert r.status_code == 200
        assert r.json().get("deleted") is True

        # Verify it's gone
        r2 = session.get(f"{API}/gallery")
        assert r2.status_code == 200
        ids = [it["id"] for it in r2.json()]
        assert TestGallery.created_id not in ids

    def test_delete_nonexistent_artwork(self, session):
        r = session.delete(f"{API}/gallery/00000000-0000-0000-0000-000000000000")
        assert r.status_code == 404


# --- PDF ---
class TestPDF:
    def test_pdf_italian(self, session):
        r = session.get(f"{API}/pdf", params={"lang": "it"}, timeout=120)
        assert r.status_code == 200, r.text[:500]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "attachment" in cd.lower()
        assert "ciclo-acqua-libretto.pdf" in cd
        assert r.content[:4] == b"%PDF"
        assert len(r.content) > 1000


# --- Seasonal Diary ---
class TestSeasonalDiary:
    created_ids = []

    def test_create_artwork_with_valid_season(self, session):
        for season in ("spring", "summer", "autumn", "winter"):
            r = session.post(
                f"{API}/gallery",
                json={
                    "scene_id": "01-sun-sea",
                    "child_name": f"TEST_{season}",
                    "image_data": PNG_1x1,
                    "season": season,
                },
            )
            assert r.status_code == 200, r.text
            data = r.json()
            assert data["season"] == season
            TestSeasonalDiary.created_ids.append(data["id"])

    def test_create_artwork_invalid_season_nullified(self, session):
        r = session.post(
            f"{API}/gallery",
            json={
                "scene_id": "01-sun-sea",
                "child_name": "TEST_invalid_season",
                "image_data": PNG_1x1,
                "season": "xyz",
            },
        )
        assert r.status_code == 200, r.text
        data = r.json()
        assert data["season"] is None
        TestSeasonalDiary.created_ids.append(data["id"])

    def test_create_artwork_no_season_is_null(self, session):
        r = session.post(
            f"{API}/gallery",
            json={
                "scene_id": "01-sun-sea",
                "child_name": "TEST_no_season",
                "image_data": PNG_1x1,
            },
        )
        assert r.status_code == 200, r.text
        assert r.json()["season"] is None
        TestSeasonalDiary.created_ids.append(r.json()["id"])

    def test_seasonal_diary_groups_structure(self, session):
        r = session.get(f"{API}/seasonal-diary")
        assert r.status_code == 200
        groups = r.json()
        assert isinstance(groups, list)
        assert len(groups) == 4
        seasons = [g["season"] for g in groups]
        assert seasons == ["spring", "summer", "autumn", "winter"]
        labels_it = {g["season"]: g["label_it"] for g in groups}
        labels_en = {g["season"]: g["label_en"] for g in groups}
        assert labels_it == {"spring": "Primavera", "summer": "Estate", "autumn": "Autunno", "winter": "Inverno"}
        assert labels_en == {"spring": "Spring", "summer": "Summer", "autumn": "Autumn", "winter": "Winter"}
        for g in groups:
            assert isinstance(g["items"], list)

    def test_seasonal_diary_items_in_correct_group(self, session):
        r = session.get(f"{API}/seasonal-diary")
        assert r.status_code == 200
        groups = {g["season"]: g["items"] for g in r.json()}
        # Find our TEST_winter created item must appear under winter only
        winter_ids = [it["id"] for it in groups["winter"]]
        # find the winter id we created
        winter_created = None
        for cid in TestSeasonalDiary.created_ids:
            for it in groups["winter"]:
                if it["id"] == cid and it.get("child_name") == "TEST_winter":
                    winter_created = cid
        assert winter_created is not None, f"TEST_winter not found in winter group; ids={winter_ids}"
        # Must NOT appear in other groups
        for s in ("spring", "summer", "autumn"):
            other_ids = [it["id"] for it in groups[s]]
            assert winter_created not in other_ids

    def test_seasonal_diary_pdf_it(self, session):
        r = session.get(f"{API}/seasonal-diary/pdf", params={"lang": "it"}, timeout=120)
        assert r.status_code == 200, r.text[:300]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "diario-stagionale.pdf" in cd
        assert r.content[:4] == b"%PDF"
        assert len(r.content) > 1000

    def test_seasonal_diary_pdf_en(self, session):
        r = session.get(f"{API}/seasonal-diary/pdf", params={"lang": "en"}, timeout=120)
        assert r.status_code == 200, r.text[:300]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "seasonal-diary.pdf" in cd
        assert r.content[:4] == b"%PDF"

    def test_cleanup(self, session):
        for cid in TestSeasonalDiary.created_ids:
            session.delete(f"{API}/gallery/{cid}")


    def test_pdf_english(self, session):
        r = session.get(f"{API}/pdf", params={"lang": "en"}, timeout=120)
        assert r.status_code == 200, r.text[:500]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "water-cycle-coloring-book.pdf" in cd
        assert r.content[:4] == b"%PDF"
        assert len(r.content) > 1000


# --- New scene outlines (13-32) ---
class TestNewSceneOutlines:
    @pytest.mark.parametrize("scene_id", [
        "13-well", "14-mill", "15-waterfall", "16-droplet", "17-mirror-lake",
        "18-puddle", "19-shell", "20-paper-boat", "21-ducks", "22-swan",
        "23-dragonfly", "24-snail", "25-watering", "26-frost", "27-fog",
        "28-icicle", "29-bubbles", "30-sun-pond", "31-rain-tree", "32-water-flower",
    ])
    def test_outline_for_new_scene(self, session, scene_id):
        r = session.get(f"{API}/scenes/{scene_id}/outline")
        assert r.status_code == 200, f"{scene_id} -> {r.status_code}"
        assert "image/svg+xml" in r.headers.get("content-type", "")
        body = r.text
        assert "<svg" in body
        # SVG must have meaningful content
        assert len(body) > 200, f"SVG body too short for {scene_id} ({len(body)} chars)"


# --- KDP Publishing endpoints ---
class TestKDP:
    def test_kdp_interior_it(self, session):
        r = session.get(f"{API}/kdp/interior", params={"lang": "it"}, timeout=180)
        assert r.status_code == 200, r.text[:500]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "kdp-ciclo-acqua-interior-IT.pdf" in cd
        assert r.content[:4] == b"%PDF"
        assert len(r.content) > 5000

        # Inspect with pypdf
        from pypdf import PdfReader
        import io as _io
        reader = PdfReader(_io.BytesIO(r.content))
        page_count = len(reader.pages)
        # KDP requires even page count, minimum 24
        assert page_count >= 24, f"page_count={page_count} below KDP min"
        assert page_count % 2 == 0, f"page_count={page_count} must be EVEN for KDP"
        # Spec asks for 78 pages
        assert page_count == 78, f"expected 78 pages, got {page_count}"

        # Mediabox should be 8.75 x 8.75 inches = 630x630 pt (trim 8.5 + bleed 0.125 each side)
        page0 = reader.pages[0]
        mb = page0.mediabox
        w = float(mb.width)
        h = float(mb.height)
        assert abs(w - 630.0) < 0.5, f"mediabox width {w} != 630pt (8.75in)"
        assert abs(h - 630.0) < 0.5, f"mediabox height {h} != 630pt (8.75in)"

    def test_kdp_interior_en(self, session):
        r = session.get(f"{API}/kdp/interior", params={"lang": "en"}, timeout=180)
        assert r.status_code == 200, r.text[:500]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "kdp-water-cycle-interior-EN.pdf" in cd
        assert r.content[:4] == b"%PDF"

        from pypdf import PdfReader
        import io as _io
        reader = PdfReader(_io.BytesIO(r.content))
        page_count = len(reader.pages)
        assert page_count == 78
        assert page_count % 2 == 0
        mb = reader.pages[0].mediabox
        assert abs(float(mb.width) - 630.0) < 0.5
        assert abs(float(mb.height) - 630.0) < 0.5

    def test_kdp_cover_it(self, session):
        r = session.get(f"{API}/kdp/cover", params={"lang": "it"}, timeout=120)
        assert r.status_code == 200, r.text[:500]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "kdp-ciclo-acqua-cover-IT.pdf" in cd
        assert r.content[:4] == b"%PDF"

        from pypdf import PdfReader
        import io as _io
        reader = PdfReader(_io.BytesIO(r.content))
        # Cover must be a single page combined panel
        assert len(reader.pages) == 1
        mb = reader.pages[0].mediabox
        w = float(mb.width)
        h = float(mb.height)
        # Height: 8.75" = 630pt
        assert abs(h - 630.0) < 0.5, f"cover height {h} != 630pt"
        # Width: ~17.6" = ~1267pt (back 8.625 + spine 0.176 + front 8.625 + ... but spec says ~17.6)
        # Allow tolerance: between 17 and 18 inches
        assert 17 * 72 <= w <= 18 * 72, f"cover width {w}pt outside expected ~17.6in range"

    def test_kdp_cover_en(self, session):
        r = session.get(f"{API}/kdp/cover", params={"lang": "en"}, timeout=120)
        assert r.status_code == 200, r.text[:500]
        cd = r.headers.get("content-disposition", "")
        assert "kdp-water-cycle-cover-EN.pdf" in cd
        assert r.content[:4] == b"%PDF"
        from pypdf import PdfReader
        import io as _io
        reader = PdfReader(_io.BytesIO(r.content))
        assert len(reader.pages) == 1
        mb = reader.pages[0].mediabox
        assert abs(float(mb.height) - 630.0) < 0.5

    def test_kdp_cover_custom_pages(self, session):
        # Default cover spine width
        r1 = session.get(f"{API}/kdp/cover", params={"lang": "it"}, timeout=120)
        assert r1.status_code == 200
        from pypdf import PdfReader
        import io as _io
        w_default = float(PdfReader(_io.BytesIO(r1.content)).pages[0].mediabox.width)

        # Custom pages=100 should give a wider spine -> wider total
        r2 = session.get(f"{API}/kdp/cover", params={"lang": "it", "pages": 100}, timeout=120)
        assert r2.status_code == 200
        w_100 = float(PdfReader(_io.BytesIO(r2.content)).pages[0].mediabox.width)
        # 100 pages > 78 pages, so spine is wider, so cover is wider
        assert w_100 > w_default, (
            f"100-page cover ({w_100}pt) should be wider than default ({w_default}pt)"
        )
