import React from "react";
import { useI18n } from "../i18n";

export default function LanguageToggle() {
  const { lang, setLang, t } = useI18n();
  return (
    <div
      className="inline-flex items-center bg-[#F4ECE1] rounded-full p-1 border border-[#E6D8C8]"
      data-testid="lang-toggle"
    >
      {["it", "en"].map((code) => (
        <button
          key={code}
          onClick={() => setLang(code)}
          data-testid={`lang-${code}`}
          className={`px-4 py-1.5 rounded-full text-sm font-nunito font-bold transition-all duration-300 ${
            lang === code
              ? "bg-[#FDFBF7] text-[#4A3F35] shadow-[0_2px_8px_rgba(74,63,53,0.08)]"
              : "text-[#8A7969] hover:text-[#4A3F35]"
          }`}
        >
          {code === "it" ? t("italian") : t("english")}
        </button>
      ))}
    </div>
  );
}
