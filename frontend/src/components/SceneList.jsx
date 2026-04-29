import React from "react";
import { useI18n } from "../i18n";
import LanguageToggle from "./LanguageToggle";
import { outlineUrl, pdfUrl } from "../api";
import { ArrowLeft, Heart, Download, Sparkles } from "lucide-react";

export default function SceneList({ scenes, onPick, onBack, onGallery, onDiary }) {
  const { t, lang, titleOf } = useI18n();

  return (
    <div className="min-h-screen w-full bg-[#FDFBF7] watercolor-paper">
      <header className="flex items-center justify-between px-6 md:px-12 py-6">
        <button
          onClick={onBack}
          data-testid="back-to-cover-btn"
          className="flex items-center gap-2 text-[#4A3F35] hover:text-[#927A68] font-nunito font-semibold transition-colors"
        >
          <ArrowLeft size={18} />
          {t("backToCover")}
        </button>
        <div className="flex items-center gap-3">
          <a
            href={pdfUrl(lang)}
            data-testid="header-pdf-btn"
            className="hidden md:flex items-center gap-2 px-4 py-2 rounded-full bg-white hover:bg-[#F4ECE1] text-[#4A3F35] font-nunito font-semibold text-sm border border-[#E6D8C8] transition"
          >
            <Download size={16} /> {t("downloadPdf")}
          </a>
          <button
            onClick={onGallery}
            data-testid="header-gallery-btn"
            className="flex items-center gap-2 px-4 py-2 rounded-full bg-white hover:bg-[#F4ECE1] text-[#4A3F35] font-nunito font-semibold text-sm border border-[#E6D8C8] transition"
          >
            <Heart size={16} /> {t("gallery")}
          </button>
          <button
            onClick={onDiary}
            data-testid="header-diary-btn"
            className="hidden md:flex items-center gap-2 px-4 py-2 rounded-full bg-white hover:bg-[#F4ECE1] text-[#4A3F35] font-nunito font-semibold text-sm border border-[#E6D8C8] transition"
          >
            <Sparkles size={16} /> {t("seasonalDiary")}
          </button>
          <LanguageToggle />
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 md:px-12 pb-20">
        <div className="mb-10 md:mb-12">
          <h1 className="font-merienda text-4xl md:text-5xl text-[#4A3F35]" data-testid="scenes-title">
            {t("chooseScene")}
          </h1>
          <p className="font-merienda italic text-[#5C4F44] mt-2 text-lg">
            {t("chooseSceneSub")}
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 md:gap-8">
          {scenes.map((s) => (
            <button
              key={s.id}
              onClick={() => onPick(s)}
              data-testid={`scene-card-${s.id}`}
              className="group text-left bg-white rounded-3xl border border-[#E6D8C8] p-5 transition-all duration-500 hover:-translate-y-1 hover:shadow-[0_12px_36px_rgba(74,63,53,0.08)]"
            >
              <div
                className="rounded-2xl bg-[#F9F3EA] overflow-hidden mb-4 border border-[#E6D8C8]"
                style={{ aspectRatio: "4/3" }}
              >
                <img
                  src={outlineUrl(s.id)}
                  alt={titleOf(s)}
                  className="w-full h-full object-contain p-2 transition-transform duration-500 group-hover:scale-[1.03]"
                />
              </div>
              <p className="font-nunito text-xs uppercase tracking-[0.2em] text-[#927A68]">
                {t("sceneNumber")} {s.order}
              </p>
              <h3 className="font-merienda text-xl md:text-2xl text-[#4A3F35] mt-1">
                {titleOf(s)}
              </h3>
            </button>
          ))}
        </div>
      </main>
    </div>
  );
}
