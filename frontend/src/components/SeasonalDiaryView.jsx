import React, { useEffect, useState } from "react";
import { useI18n } from "../i18n";
import LanguageToggle from "./LanguageToggle";
import { fetchSeasonalDiary, diaryPdfUrl } from "../api";
import { ArrowLeft, Download } from "lucide-react";

const SEASON_VISUAL = {
  spring: { emoji: "✿", color: "#A3B899", bg: "#EFF3EA" },
  summer: { emoji: "☀", color: "#F5CB5C", bg: "#FBF3DD" },
  autumn: { emoji: "✦", color: "#D98A6C", bg: "#F8E8DE" },
  winter: { emoji: "❄", color: "#A9C5E8", bg: "#EAF1FA" },
};

export default function SeasonalDiaryView({ onBack }) {
  const { t, lang } = useI18n();
  const [groups, setGroups] = useState([]);
  const [loading, setLoading] = useState(true);

  const reload = async () => {
    setLoading(true);
    try {
      const data = await fetchSeasonalDiary();
      setGroups(data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    reload();
    const handler = () => reload();
    window.addEventListener("waldorf:gallery-changed", handler);
    return () =>
      window.removeEventListener("waldorf:gallery-changed", handler);
  }, []);

  const totalItems = groups.reduce((acc, g) => acc + g.items.length, 0);

  return (
    <div className="min-h-screen w-full bg-[#FDFBF7] watercolor-paper">
      <header className="flex items-center justify-between px-6 md:px-12 py-6">
        <button
          onClick={onBack}
          data-testid="diary-back-btn"
          className="flex items-center gap-2 text-[#4A3F35] hover:text-[#927A68] font-nunito font-semibold transition"
        >
          <ArrowLeft size={18} />
          {t("back")}
        </button>
        <div className="flex items-center gap-3">
          <a
            href={diaryPdfUrl(lang)}
            data-testid="diary-pdf-btn"
            className={`flex items-center gap-2 px-5 py-2 rounded-full font-nunito font-bold text-sm transition border ${
              totalItems === 0
                ? "bg-[#F4ECE1] text-[#B5A696] border-[#E6D8C8] pointer-events-none"
                : "bg-[#F5CB5C] text-[#4A3F35] border-[#E5B55A] hover:bg-[#E5B55A] hover:scale-[1.03]"
            }`}
          >
            <Download size={16} /> {t("downloadDiary")}
          </a>
          <LanguageToggle />
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 md:px-12 pb-20">
        <h1
          className="font-merienda text-4xl md:text-5xl text-[#4A3F35] mb-3"
          data-testid="diary-title"
        >
          {t("seasonalDiary")}
        </h1>
        <p className="font-merienda italic text-lg text-[#5C4F44] mb-10 max-w-2xl">
          {t("seasonalDiarySub")}
        </p>

        {loading ? (
          <div className="text-center py-16 text-[#8A7969] font-nunito italic">…</div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 md:gap-8">
            {groups.map((g) => {
              const visual = SEASON_VISUAL[g.season];
              const label = lang === "it" ? g.label_it : g.label_en;
              return (
                <section
                  key={g.season}
                  data-testid={`season-card-${g.season}`}
                  className="bg-white rounded-3xl border border-[#E6D8C8] overflow-hidden"
                >
                  <div
                    className="px-6 py-5 flex items-center justify-between"
                    style={{ backgroundColor: visual.bg }}
                  >
                    <div className="flex items-center gap-3">
                      <span
                        className="w-11 h-11 rounded-full flex items-center justify-center text-xl"
                        style={{
                          backgroundColor: "#FFFFFF",
                          color: visual.color,
                          border: `2px solid ${visual.color}`,
                        }}
                      >
                        {visual.emoji}
                      </span>
                      <h3 className="font-merienda text-2xl text-[#4A3F35]">
                        {label}
                      </h3>
                    </div>
                    <span
                      className="font-nunito font-bold text-sm rounded-full px-3 py-1"
                      style={{
                        backgroundColor: "#FFFFFF",
                        color: visual.color,
                      }}
                    >
                      {g.items.length}{" "}
                      {g.items.length === 1
                        ? t("drawingCount")
                        : t("drawingsCount")}
                    </span>
                  </div>

                  <div className="p-5">
                    {g.items.length === 0 ? (
                      <div className="py-10 text-center text-[#8A7969] font-merienda italic">
                        {t("diaryEmpty")}
                      </div>
                    ) : (
                      <div className="grid grid-cols-2 gap-3">
                        {g.items.slice(0, 6).map((it) => (
                          <div
                            key={it.id}
                            className="aspect-[4/3] rounded-xl overflow-hidden bg-[#F9F3EA] border border-[#E6D8C8]"
                          >
                            <img
                              src={it.image_data}
                              alt={
                                lang === "it"
                                  ? it.scene_title_it
                                  : it.scene_title_en
                              }
                              className="w-full h-full object-cover"
                            />
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                </section>
              );
            })}
          </div>
        )}
      </main>
    </div>
  );
}
