import React from "react";
import { useI18n } from "../i18n";
import LanguageToggle from "./LanguageToggle";
import { pdfUrl } from "../api";
import { BookOpen, Image as ImageIcon, Download, Heart, Sparkles, Printer } from "lucide-react";

export default function CoverPage({ onStart, onGallery, onDiary, onKdp, sceneCount }) {
  const { t, lang } = useI18n();

  return (
    <div className="min-h-screen w-full bg-[#FDFBF7] watercolor-paper relative overflow-hidden">
      {/* Decorative watercolor blobs */}
      <div
        aria-hidden
        className="absolute -top-20 -left-20 w-80 h-80 rounded-full opacity-40 blur-3xl"
        style={{ backgroundColor: "#F5CB5C" }}
      />
      <div
        aria-hidden
        className="absolute top-40 -right-32 w-96 h-96 rounded-full opacity-30 blur-3xl"
        style={{ backgroundColor: "#A9C5E8" }}
      />
      <div
        aria-hidden
        className="absolute bottom-0 left-1/3 w-80 h-80 rounded-full opacity-25 blur-3xl"
        style={{ backgroundColor: "#A3B899" }}
      />

      <header className="relative z-10 flex items-center justify-between px-6 md:px-12 py-6">
        <div className="font-merienda text-xl text-[#4A3F35]" data-testid="brand">
          ⊹ Waldorf · Acqua
        </div>
        <LanguageToggle />
      </header>

      <main className="relative z-10 max-w-5xl mx-auto px-6 md:px-12 py-10 md:py-16">
        <div className="space-y-6 md:space-y-8 text-left">
          <p className="font-nunito text-sm uppercase tracking-[0.25em] text-[#927A68]">
            {t("forAges")}
          </p>
          <h1
            className="font-merienda text-5xl md:text-7xl lg:text-8xl leading-[1.05] text-[#4A3F35]"
            data-testid="cover-title"
          >
            {t("appTitle")}
          </h1>
          <p className="font-merienda italic text-xl md:text-2xl text-[#5C4F44] max-w-2xl">
            {t("appSubtitle")}
          </p>

          {/* Decorative scene illustration row */}
          <div className="grid grid-cols-3 md:grid-cols-6 gap-3 md:gap-4 pt-6 max-w-2xl">
            {[
              { c: "#F5CB5C", e: "☀" },
              { c: "#A9C5E8", e: "☁" },
              { c: "#5C8FB8", e: "🌧" },
              { c: "#A3B899", e: "🌿" },
              { c: "#D98A6C", e: "🍂" },
              { c: "#FFFFFF", e: "❄" },
            ].map((it, i) => (
              <div
                key={i}
                className="aspect-square rounded-2xl flex items-center justify-center text-2xl md:text-3xl border border-[#E6D8C8] shadow-[0_4px_20px_rgba(74,63,53,0.05)]"
                style={{ backgroundColor: it.c }}
                aria-hidden
              >
                <span className="opacity-80">{it.e}</span>
              </div>
            ))}
          </div>

          <div className="flex flex-wrap gap-3 md:gap-4 pt-6">
            <button
              onClick={onStart}
              data-testid="start-btn"
              className="flex items-center gap-2 px-8 py-3.5 rounded-full bg-[#F5CB5C] hover:bg-[#E5B55A] text-[#4A3F35] font-nunito font-bold text-lg transition-all duration-300 hover:scale-[1.02] shadow-[0_4px_20px_rgba(245,203,92,0.4)]"
            >
              <BookOpen size={20} />
              {t("startJourney")}
            </button>
            <button
              onClick={onGallery}
              data-testid="cover-gallery-btn"
              className="flex items-center gap-2 px-8 py-3.5 rounded-full bg-white hover:bg-[#F4ECE1] text-[#4A3F35] font-nunito font-bold text-lg border border-[#E6D8C8] transition-all duration-300 hover:scale-[1.02]"
            >
              <Heart size={20} />
              {t("galleryView")}
            </button>
            <button
              onClick={onDiary}
              data-testid="cover-diary-btn"
              className="flex items-center gap-2 px-8 py-3.5 rounded-full bg-white hover:bg-[#F4ECE1] text-[#4A3F35] font-nunito font-bold text-lg border border-[#E6D8C8] transition-all duration-300 hover:scale-[1.02]"
            >
              <Sparkles size={20} />
              {t("seasonalDiary")}
            </button>
            <button
              onClick={onKdp}
              data-testid="cover-kdp-btn"
              className="flex items-center gap-2 px-8 py-3.5 rounded-full bg-[#4A3F35] hover:bg-[#3B2E25] text-[#FDFBF7] font-nunito font-bold text-lg transition-all duration-300 hover:scale-[1.02] shadow-[0_4px_20px_rgba(74,63,53,0.25)]"
            >
              <Printer size={20} />
              Pubblica su KDP
            </button>
            <a
              href={pdfUrl(lang)}
              data-testid="cover-pdf-btn"
              className="flex items-center gap-2 px-8 py-3.5 rounded-full bg-white hover:bg-[#F4ECE1] text-[#4A3F35] font-nunito font-bold text-lg border border-[#E6D8C8] transition-all duration-300 hover:scale-[1.02]"
            >
              <Download size={20} />
              {t("downloadPdf")}
            </a>
          </div>

          <p className="text-sm font-nunito text-[#8A7969] pt-6">
            {sceneCount} {t("chooseSceneSub").toLowerCase()}
          </p>
        </div>
      </main>

      <footer className="relative z-10 px-6 md:px-12 py-8 text-center font-nunito text-xs text-[#927A68]">
        ⊹ Made with care · ispirato a Rudolf Steiner
      </footer>
    </div>
  );
}
