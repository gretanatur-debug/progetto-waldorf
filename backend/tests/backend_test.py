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
        assert data.get("scenes") == 12


# --- Scenes listing ---
class TestScenes:
    def test_list_scenes_returns_12(self, session):
        r = session.get(f"{API}/scenes")
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) == 12
        first = data[0]
        for k in ("id", "order", "title_it", "title_en", "poem_it", "poem_en", "has_watercolor"):
            assert k in first, f"missing key {k}"
        # ordering preserved 1..12
        orders = [s["order"] for s in data]
        assert orders == sorted(orders)
        assert orders[0] == 1 and orders[-1] == 12
        # First scene id matches expected
        assert data[0]["id"] == "01-sun-sea"
        assert isinstance(first["has_watercolor"], bool)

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

    def test_pdf_english(self, session):
        r = session.get(f"{API}/pdf", params={"lang": "en"}, timeout=120)
        assert r.status_code == 200, r.text[:500]
        assert "application/pdf" in r.headers.get("content-type", "")
        cd = r.headers.get("content-disposition", "")
        assert "water-cycle-coloring-book.pdf" in cd
        assert r.content[:4] == b"%PDF"
        assert len(r.content) > 1000
