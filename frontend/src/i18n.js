import React, { createContext, useContext, useState, useEffect } from "react";

const I18nContext = createContext(null);

const TRANSLATIONS = {
  it: {
    appTitle: "Il Ciclo dell'Acqua",
    appSubtitle: "Un libretto da colorare ispirato alla pedagogia Waldorf",
    forAges: "Per bambini dai 4 agli 8 anni",
    startJourney: "Inizia il Viaggio",
    chooseScene: "Scegli una Scena",
    chooseSceneSub: "Dodici piccoli racconti per scoprire l'acqua",
    back: "Indietro",
    backToScenes: "Torna alle Scene",
    backToCover: "Torna alla Copertina",
    gallery: "La Galleria",
    galleryEmpty: "La galleria è ancora vuota. Colora il tuo primo disegno!",
    download: "Scarica il Libretto",
    downloadPdf: "Scarica PDF",
    save: "Salva nella Galleria",
    saved: "Disegno salvato!",
    name: "Nome del bambino (facoltativo)",
    brush: "Pennello",
    fill: "Riempi",
    eraser: "Gomma",
    clear: "Pulisci tutto",
    undo: "Annulla",
    redo: "Rifai",
    sizeLabel: "Spessore",
    waterColorPreview: "Anteprima Acquerello",
    generateAi: "Genera con AI",
    generating: "Sto dipingendo…",
    yourDrawings: "I tuoi disegni",
    delete: "Elimina",
    confirmDelete: "Eliminare questo disegno?",
    by: "di",
    poemTitle: "Filastrocca",
    sceneNumber: "Scena",
    cyclePoem:
      "L'acqua sale, l'acqua scende,\nl'acqua canta e ci sorprende.",
    galleryView: "Vedi la Galleria",
    languageLabel: "Lingua",
    italian: "IT",
    english: "EN",
    aiTab: "Acquerello",
    outlineTab: "Da colorare",
    season: "Stagione",
    spring: "Primavera",
    summer: "Estate",
    autumn: "Autunno",
    winter: "Inverno",
    seasonalDiary: "Diario Stagionale",
    seasonalDiarySub: "Un disegno per ogni stagione, da regalare ai nonni",
    downloadDiary: "Scarica il Ricordo",
    diaryEmpty: "Nessun disegno per questa stagione. Colora!",
    drawingsCount: "disegni",
    drawingCount: "disegno",
  },
  en: {
    appTitle: "The Water Cycle",
    appSubtitle: "A coloring book inspired by Waldorf pedagogy",
    forAges: "For children ages 4 to 8",
    startJourney: "Begin the Journey",
    chooseScene: "Choose a Scene",
    chooseSceneSub: "Twelve little stories to discover water",
    back: "Back",
    backToScenes: "Back to Scenes",
    backToCover: "Back to the Cover",
    gallery: "The Gallery",
    galleryEmpty: "The gallery is still empty. Color your first drawing!",
    download: "Download the Book",
    downloadPdf: "Download PDF",
    save: "Save to the Gallery",
    saved: "Drawing saved!",
    name: "Child's name (optional)",
    brush: "Brush",
    fill: "Fill",
    eraser: "Eraser",
    clear: "Clear all",
    undo: "Undo",
    redo: "Redo",
    sizeLabel: "Thickness",
    waterColorPreview: "Watercolor Preview",
    generateAi: "Generate with AI",
    generating: "Painting in progress…",
    yourDrawings: "Your drawings",
    delete: "Delete",
    confirmDelete: "Delete this drawing?",
    by: "by",
    poemTitle: "Poem",
    sceneNumber: "Scene",
    cyclePoem: "Water rises, water falls,\nwater sings and water calls.",
    galleryView: "View the Gallery",
    languageLabel: "Language",
    italian: "IT",
    english: "EN",
    aiTab: "Watercolor",
    outlineTab: "To color",
    season: "Season",
    spring: "Spring",
    summer: "Summer",
    autumn: "Autumn",
    winter: "Winter",
    seasonalDiary: "Seasonal Diary",
    seasonalDiarySub: "One drawing per season, to gift to grandparents",
    downloadDiary: "Download the Keepsake",
    diaryEmpty: "No drawings for this season yet. Color one!",
    drawingsCount: "drawings",
    drawingCount: "drawing",
  },
};

export function I18nProvider({ children }) {
  const [lang, setLang] = useState(() => localStorage.getItem("waldorf-lang") || "it");
  useEffect(() => {
    localStorage.setItem("waldorf-lang", lang);
  }, [lang]);

  const t = (key) => TRANSLATIONS[lang]?.[key] ?? key;
  const titleOf = (scene) => (lang === "it" ? scene.title_it : scene.title_en);
  const poemOf = (scene) => (lang === "it" ? scene.poem_it : scene.poem_en);

  return (
    <I18nContext.Provider value={{ lang, setLang, t, titleOf, poemOf }}>
      {children}
    </I18nContext.Provider>
  );
}

export const useI18n = () => useContext(I18nContext);
