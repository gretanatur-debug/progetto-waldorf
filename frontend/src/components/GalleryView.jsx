import React, { useEffect, useState } from "react";
import { useI18n } from "../i18n";
import LanguageToggle from "./LanguageToggle";
import { fetchGallery, deleteArtwork } from "../api";
import { ArrowLeft, Trash2 } from "lucide-react";

export default function GalleryView({ onBack }) {
  const { t, lang } = useI18n();
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);

  const reload = async () => {
    setLoading(true);
    try {
      const data = await fetchGallery();
      setItems(data);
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
    return () => window.removeEventListener("waldorf:gallery-changed", handler);
  }, []);

  const handleDelete = async (id) => {
    if (!window.confirm(t("confirmDelete"))) return;
    await deleteArtwork(id);
    reload();
  };

  return (
    <div className="min-h-screen w-full bg-[#FDFBF7] watercolor-paper">
      <header className="flex items-center justify-between px-6 md:px-12 py-6">
        <button
          onClick={onBack}
          data-testid="gallery-back-btn"
          className="flex items-center gap-2 text-[#4A3F35] hover:text-[#927A68] font-nunito font-semibold transition"
        >
          <ArrowLeft size={18} />
          {t("back")}
        </button>
        <LanguageToggle />
      </header>

      <main className="max-w-7xl mx-auto px-6 md:px-12 pb-20">
        <h1 className="font-merienda text-4xl md:text-5xl text-[#4A3F35] mb-3" data-testid="gallery-title">
          {t("gallery")}
        </h1>
        <p className="font-merienda italic text-lg text-[#5C4F44] mb-10">
          {t("yourDrawings")}
        </p>

        {loading ? (
          <div className="text-center py-16 text-[#8A7969] font-nunito italic">…</div>
        ) : items.length === 0 ? (
          <div
            data-testid="gallery-empty"
            className="text-center py-20 bg-white rounded-3xl border border-dashed border-[#E6D8C8]"
          >
            <p className="font-merienda italic text-xl text-[#8A7969]">
              {t("galleryEmpty")}
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 md:gap-8">
            {items.map((it) => (
              <div
                key={it.id}
                data-testid={`gallery-item-${it.id}`}
                className="group bg-white rounded-3xl border border-[#E6D8C8] overflow-hidden transition-all duration-500 hover:-translate-y-1 hover:shadow-[0_12px_36px_rgba(74,63,53,0.08)]"
              >
                <div className="aspect-[4/3] bg-[#F9F3EA] overflow-hidden">
                  <img
                    src={it.image_data}
                    alt={lang === "it" ? it.scene_title_it : it.scene_title_en}
                    className="w-full h-full object-cover"
                  />
                </div>
                <div className="p-4 flex items-center justify-between gap-3">
                  <div className="min-w-0">
                    <h4 className="font-merienda text-lg text-[#4A3F35] truncate">
                      {lang === "it" ? it.scene_title_it : it.scene_title_en}
                    </h4>
                    {it.child_name && (
                      <p className="font-nunito text-sm text-[#8A7969] truncate">
                        {t("by")} {it.child_name}
                      </p>
                    )}
                    {it.season && (
                      <p
                        data-testid={`gallery-season-${it.id}`}
                        className="font-nunito text-xs uppercase tracking-[0.18em] text-[#927A68] mt-1"
                      >
                        {it.season === "spring"
                          ? "✿ "
                          : it.season === "summer"
                          ? "☀ "
                          : it.season === "autumn"
                          ? "✦ "
                          : "❄ "}
                        {t(it.season)}
                      </p>
                    )}
                  </div>
                  <button
                    onClick={() => handleDelete(it.id)}
                    data-testid={`gallery-delete-${it.id}`}
                    className="p-2 rounded-full text-[#D96C5C] hover:bg-[#FBEAE5] transition"
                    aria-label={t("delete")}
                  >
                    <Trash2 size={18} />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}
