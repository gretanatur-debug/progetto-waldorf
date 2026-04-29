import React, { useEffect, useState } from "react";
import { useI18n } from "../i18n";
import { watercolorUrl, requestWatercolor } from "../api";
import { Sparkles } from "lucide-react";

export default function WatercolorPreview({ scene }) {
  const { t } = useI18n();
  const [status, setStatus] = useState(scene.has_watercolor ? "ready" : "idle");
  const [bust, setBust] = useState(0);

  useEffect(() => {
    setStatus(scene.has_watercolor ? "ready" : "idle");
  }, [scene.id, scene.has_watercolor]);

  // If user requested generation, poll for ready
  useEffect(() => {
    if (status !== "generating") return;
    let stop = false;
    const tick = async () => {
      try {
        const res = await fetch(watercolorUrl(scene.id), { method: "HEAD" });
        if (!stop && res.ok) {
          setBust(Date.now());
          setStatus("ready");
          return;
        }
      } catch (e) {}
      if (!stop) setTimeout(tick, 3000);
    };
    setTimeout(tick, 3000);
    return () => {
      stop = true;
    };
  }, [status, scene.id]);

  const onGenerate = async () => {
    try {
      setStatus("generating");
      const res = await requestWatercolor(scene.id);
      if (res.status === "ready") {
        setBust(Date.now());
        setStatus("ready");
      }
    } catch (e) {
      console.error(e);
      setStatus("idle");
    }
  };

  return (
    <div className="bg-white rounded-2xl border border-[#E6D8C8] p-4 shadow-[0_4px_24px_rgba(74,63,53,0.05)]">
      <div className="flex items-center justify-between mb-3">
        <h3 className="font-merienda text-lg text-[#4A3F35]" data-testid="watercolor-heading">
          {t("waterColorPreview")}
        </h3>
        {status !== "ready" && (
          <button
            onClick={onGenerate}
            disabled={status === "generating"}
            data-testid="generate-watercolor-btn"
            className="flex items-center gap-2 px-4 py-2 rounded-full bg-[#F5CB5C] text-[#4A3F35] hover:bg-[#E5B55A] font-nunito font-semibold text-sm transition-all duration-300 hover:scale-[1.03] disabled:opacity-60"
          >
            <Sparkles size={16} />
            {status === "generating" ? t("generating") : t("generateAi")}
          </button>
        )}
      </div>

      <div
        className="relative w-full rounded-xl bg-[#F9F3EA] overflow-hidden border border-[#E6D8C8]"
        style={{ aspectRatio: "4 / 3" }}
        data-testid="watercolor-preview"
      >
        {status === "ready" ? (
          <img
            src={`${watercolorUrl(scene.id)}${bust ? `?b=${bust}` : ""}`}
            alt="watercolor"
            className="w-full h-full object-cover"
          />
        ) : status === "generating" ? (
          <div className="absolute inset-0 flex items-center justify-center text-[#8A7969] font-nunito text-sm italic">
            {t("generating")}
          </div>
        ) : (
          <div className="absolute inset-0 flex items-center justify-center text-[#8A7969] font-nunito text-sm italic px-6 text-center">
            {t("generateAi")} ✨
          </div>
        )}
      </div>
    </div>
  );
}
