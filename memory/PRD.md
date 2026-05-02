# PRD — Libretto da Colorare Waldorf · Il Ciclo dell'Acqua

## Original Problem Statement
> Libretto da colorare Waldorf per bambini 4-8 anni: il ciclo dell'acqua illustrato con immagini morbide ispirate alla pedagogia Steiner.
>
> **Goal evoluto**: l'utente Elaria Cavanna vuole pubblicare libri da colorare nella nicchia Waldorf su **Amazon KDP**.

## User
- **Elaria Cavanna** — autrice/illustratrice, target nicchia Waldorf su Amazon KDP

## User Choices
- Formato: **8.5 × 8.5"** (KDP square)
- Edizioni: **due libri separati** IT + EN, stessa collana "I Libretti Waldorf / The Waldorf Coloring Books"
- 32 scene del ciclo dell'acqua + filastrocche bilingue
- Contenuto editoriale: dedica, intro per genitori/maestre, glossario Waldorf, ricette stagionali, attività con l'acqua
- Cover KDP-ready (fronte + dorso + retro, dorso calcolato sul page count reale)

## Architettura
- **Backend FastAPI + MongoDB**:
  - Endpoint web app: scenes, outline, watercolor (Gemini Nano Banana via EMERGENT_LLM_KEY), gallery CRUD, PDF base, seasonal-diary
  - Endpoint **KDP**: `/api/kdp/interior?lang=it|en` e `/api/kdp/cover?lang=it|en[&pages=N]`
  - 32 SVG line-art outline (in `scene_outlines.py` + `scene_outlines_extra.py`)
  - Modulo `kdp_book.py` con costruzione PDF print-ready 8.5x8.5" + bleed 0.125", 78 pagine pari, contenuti editoriali completi, cover combinata con dorso dinamico
- **Frontend React**:
  - Cover, SceneList (32 scene), ColoringView (canvas + filastrocca + watercolor preview + selettore stagione)
  - GalleryView, SeasonalDiaryView, **KdpPublishView** (4 download + istruzioni passo-passo per Amazon KDP)
  - i18n IT/EN persistente (localStorage)

## What's been implemented (gen-2026)
- ✅ 32 scene del ciclo dell'acqua con SVG outline hand-crafted Waldorf-style
- ✅ Filastrocche bilingue IT/EN per tutte e 32 le scene
- ✅ Web app interattiva: canvas, palette, brush/fill/eraser, undo/redo, save, galleria
- ✅ Anteprima acquerello AI Gemini Nano Banana (background task)
- ✅ Diario Stagionale (4 stagioni, PDF ricordo annuale)
- ✅ **KDP interior PDF** 8.5x8.5" + bleed, 78 pagine pari, generato per IT e EN
- ✅ **KDP cover PDF** combinata (back + spine + front), dorso calcolato auto sul page count
- ✅ Contenuti editoriali: dedica, intro, glossario, 4 ricette stagionali, 6 attività con l'acqua
- ✅ Pagina KdpPublishView con 4 download diretti + 8 step di istruzioni Amazon KDP
- ✅ Estetica Waldorf: Merienda + Nunito, palette beeswax/lana/acquerello, NO AI-slop
- ✅ Test: backend **49/49** pass + frontend tutti verdi (100%)

## Backlog (P1/P2)
- **P1** — Sostituire la cover con illustrazione acquerello dipinta a mano (commissionata o generata mirata) per maggior appeal Amazon
- **P1** — Aggiungere endpoint `/api/kdp/info` con metadati live (page count, spine width) così la UI non ha numeri hardcoded
- **P2** — Pagina con tabella scena→stagione (per lettore adulto, prima del glossario)
- **P2** — Cover con illustrazione personalizzabile (upload da utente)
- **P2** — Esportazione PDF singolo disegno colorato dal canvas
- **P3** — Versione 2 del libretto (collana): "I Quattro Elementi", "L'Anno e le sue Feste"
- **P3** — Quaderno bambino: PDF stampabile delle proprie creazioni con dedica per i nonni

## Next Action Items
- [ ] Elaria scarica i 4 PDF e li carica su kdp.amazon.com → pubblica il libro
- [ ] (opzionale) Far disegnare a mano una copertina più ricca da illustratrice Waldorf
- [ ] Validare il print proof Amazon KDP (proof copy fisica) prima di rendere il libro live

## Test Credentials
Nessuno — l'app non ha autenticazione utente.
