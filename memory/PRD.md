# PRD — Libretto da Colorare Waldorf · Il Ciclo dell'Acqua

## Original Problem Statement
> Libretto da colorare Waldorf per bambini 4-8 anni: il ciclo dell'acqua illustrato con immagini morbide ispirate alla pedagogia Steiner. Natura, stagioni, gocce, nuvole e ruscelli da colorare.

## User Choices (raccolte all'avvio)
- Formato: **App web interattiva** + **PDF stampabile**
- Illustrazioni: **AI Gemini Nano Banana** (acquerello Waldorf) come anteprima; line-art SVG come base coloring
- Contenuto: **Set esteso 12 scene** con stagioni e animaletti
- Lingua: **IT/EN multilingua**
- Extra: **Filastrocche Waldorf** per ogni scena + **Galleria** disegni dei bambini

## User Personas
- **Bambino 4-8 anni** — colora intuitivamente con tap/tocco, palette colori naturali
- **Genitore / maestra Waldorf** — sceglie scene, scarica PDF, salva i disegni nella galleria
- **Educatore Steiner** — apprezza l'estetica fatta a mano, le filastrocche, le stagioni

## Architettura
- Backend: FastAPI + MongoDB (`gallery` collection per i disegni salvati)
- Frontend: React + Tailwind + Lucide; HTML5 Canvas con flood-fill, brush morbido, undo/redo
- AI: emergentintegrations + EMERGENT_LLM_KEY → Gemini Nano Banana (gemini-3.1-flash-image-preview)
- PDF: reportlab + svglib (libcairo) per embeddare gli outline SVG
- i18n: context React + localStorage (chiave `waldorf-lang`)

## Core Requirements (statici)
- 12 scene del ciclo dell'acqua (sole/mare, nuvole, pioggia, ruscello, fiume, stagno, neve, rugiada, arcobaleno, rana, pesce, ciclo completo)
- Ogni scena = SVG outline + filastrocca IT/EN + prompt AI
- Canvas con: pennello morbido, secchiello con flood-fill che rispetta i contorni, gomma, 4 spessori, 12 colori palette Waldorf, undo/redo, pulisci tutto, salva
- Anteprima acquerello AI generata on-demand in background task
- Galleria disegni con miniature, nome bambino, eliminazione
- Download PDF libretto stampabile in IT/EN

## What's been implemented (2026-01)
- ✅ Backend FastAPI con 14 endpoint API (scenes, outline, watercolor, generate-watercolor, gallery CRUD, PDF, seasonal-diary, seasonal-diary/pdf)
- ✅ 12 scene con SVG outline hand-crafted in stile Waldorf
- ✅ Filastrocche Waldorf originali bilingue IT/EN per tutte le scene
- ✅ Integrazione Gemini Nano Banana via EMERGENT_LLM_KEY (background task, non bloccante)
- ✅ Cover page con titolo Merienda, palette terra, IT/EN toggle, 4 CTA (Inizia/Galleria/Diario/PDF)
- ✅ SceneList con grid responsive di 12 carte e anteprima outline
- ✅ ColoringView con canvas + palette + tools + poem panel + anteprima acquerello + **selettore stagione**
- ✅ Canvas: pennello morbido, flood-fill che rispetta gli outline, gomma, 4 size, undo/redo, clear
- ✅ Save artwork → MongoDB (base64 PNG composto canvas+overlay) **con tag stagione**
- ✅ Galleria con miniature, nome bambino, **badge stagione**, delete
- ✅ Download PDF stampabile (reportlab+svglib, A4, copertina + 12 pagine outline+filastrocca)
- ✅ **Diario Stagionale**: 4 carte stagione (Primavera/Estate/Autunno/Inverno) con palette dedicata, conteggio disegni e miniature, link "Scarica il Ricordo" → PDF annuale con tutti i disegni del bambino raggruppati per stagione
- ✅ Default season hint per ogni scena (es. neve→inverno, sole/mare→estate)
- ✅ i18n IT/EN con persistenza localStorage
- ✅ Estetica Waldorf: Merienda + Nunito, palette beeswax/lana/acquerello, NO AI-slop
- ✅ Backend testing: 24/24 pass (100%)
- ✅ Frontend testing: tutte le assertion pass (100%)

## Backlog (P1/P2)
- **P1** — Cache-busting su anteprime outline dopo rigenerazione AI
- **P1** — Stato di errore nella generazione watercolor (oggi swallow nel logger)
- **P2** — Routing URL profondo (refresh torna sempre alla copertina)
- **P2** — Validazione MIME/PNG signature per `image_data` salvato in galleria
- **P2** — Pre-generazione batch dei 12 acquerelli AI all'avvio (lazy oggi)
- **P2** — Modalità "lettura" con musica dolce di sottofondo
- **P3** — Esportazione singolo disegno colorato come PDF
- **P3** — Account multipli per più bambini

## Next Action Items
- [ ] Validare il flusso AI watercolor end-to-end con quota Gemini effettiva
- [ ] Migliorare gestione errori AI (status persistente in DB)
- [ ] Aggiungere meta tag SEO + favicon Waldorf
