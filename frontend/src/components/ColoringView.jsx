import React from "react";
import { useI18n } from "../i18n";
import LanguageToggle from "./LanguageToggle";
import { outlineUrl } from "../api";
import ColoringCanvas from "./ColoringCanvas";
import WatercolorPreview from "./WatercolorPreview";
import { ArrowLeft, ChevronLeft, ChevronRight } from "lucide-react";

export default function ColoringView({ scene, scenes, onBack, onSwitchScene }) {
  const { t, titleOf, poemOf } = useI18n();
  const idx = scenes.findIndex((s) => s.id === scene.id);
  const prev = idx > 0 ? scenes[idx - 1] : null;
  const next = idx < scenes.length - 1 ? scenes[idx + 1] : null;

  return (
    <div className="min-h-screen w-full bg-[#FDFBF7] watercolor-paper">
      <header className="flex items-center justify-between px-6 md:px-12 py-6 gap-4 flex-wrap">
        <button
          onClick={onBack}
          data-testid="back-to-scenes-btn"
          className="flex items-center gap-2 text-[#4A3F35] hover:text-[#927A68] font-nunito font-semibold transition"
        >
          <ArrowLeft size={18} />
          {t("backToScenes")}
        </button>
        <div className="flex items-center gap-3">
          <button
            disabled={!prev}
            onClick={() => prev && onSwitchScene(prev)}
            data-testid="prev-scene-btn"
            className="p-2.5 rounded-full bg-white border border-[#E6D8C8] hover:bg-[#F4ECE1] disabled:opacity-30 transition"
          >
            <ChevronLeft size={18} />
          </button>
          <span className="font-nunito text-sm text-[#8A7969] tabular-nums">
            {idx + 1} / {scenes.length}
          </span>
          <button
            disabled={!next}
            onClick={() => next && onSwitchScene(next)}
            data-testid="next-scene-btn"
            className="p-2.5 rounded-full bg-white border border-[#E6D8C8] hover:bg-[#F4ECE1] disabled:opacity-30 transition"
          >
            <ChevronRight size={18} />
          </button>
          <LanguageToggle />
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 md:px-12 pb-16">
        <div className="mb-6">
          <p className="font-nunito text-xs uppercase tracking-[0.25em] text-[#927A68]">
            {t("sceneNumber")} {scene.order}
          </p>
          <h1
            className="font-merienda text-3xl md:text-5xl text-[#4A3F35] mt-1"
            data-testid="scene-title"
          >
            {titleOf(scene)}
          </h1>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-[1.6fr_1fr] gap-8 md:gap-10">
          <div>
            <ColoringCanvas scene={scene} outlineSvgUrl={outlineUrl(scene.id)} />
          </div>

          <aside className="space-y-6">
            <div
              className="bg-[#F9F3EA] rounded-3xl border border-[#E6D8C8] p-7 md:p-9"
              data-testid="poem-panel"
            >
              <p className="font-nunito text-xs uppercase tracking-[0.25em] text-[#927A68] mb-3">
                {t("poemTitle")}
              </p>
              <pre
                className="font-merienda italic text-lg md:text-xl text-[#5C4F44] whitespace-pre-wrap leading-loose"
                data-testid="poem-text"
              >
                {poemOf(scene)}
              </pre>
            </div>
            <WatercolorPreview scene={scene} />
          </aside>
        </div>
      </main>
    </div>
  );
}
