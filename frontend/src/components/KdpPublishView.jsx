import React from "react";
import LanguageToggle from "./LanguageToggle";
import { useI18n } from "../i18n";
import { kdpInteriorUrl, kdpCoverUrl, kdpSeoPackUrl } from "../api";
import { ArrowLeft, Download, BookOpen, FileText, Megaphone } from "lucide-react";

export default function KdpPublishView({ onBack }) {
  const { t } = useI18n();

  const FILES = [
    {
      key: "interior-it",
      lang: "it",
      title: "Interno · IT",
      desc: "Libretto interno italiano · 78 pagine · 8.5×8.5\" + bleed",
      href: kdpInteriorUrl("it"),
      icon: <BookOpen size={20} />,
    },
    {
      key: "cover-it",
      lang: "it",
      title: "Copertina · IT",
      desc: "Cover combinata IT (fronte + dorso + retro) · KDP-ready",
      href: kdpCoverUrl("it"),
      icon: <FileText size={20} />,
    },
    {
      key: "interior-en",
      lang: "en",
      title: "Interior · EN",
      desc: "English interior · 78 pages · 8.5×8.5\" + bleed",
      href: kdpInteriorUrl("en"),
      icon: <BookOpen size={20} />,
    },
    {
      key: "cover-en",
      lang: "en",
      title: "Cover · EN",
      desc: "English cover (back + spine + front) · KDP-ready",
      href: kdpCoverUrl("en"),
      icon: <FileText size={20} />,
    },
  ];

  return (
    <div className="min-h-screen w-full bg-[#FDFBF7] watercolor-paper">
      <header className="flex items-center justify-between px-6 md:px-12 py-6">
        <button
          onClick={onBack}
          data-testid="kdp-back-btn"
          className="flex items-center gap-2 text-[#4A3F35] hover:text-[#927A68] font-nunito font-semibold transition"
        >
          <ArrowLeft size={18} />
          {t("back")}
        </button>
        <LanguageToggle />
      </header>

      <main className="max-w-5xl mx-auto px-6 md:px-12 pb-20">
        <p className="font-nunito text-xs uppercase tracking-[0.25em] text-[#927A68]">
          Pubblicazione · Amazon KDP
        </p>
        <h1
          className="font-merienda text-4xl md:text-5xl text-[#4A3F35] mt-2 mb-3"
          data-testid="kdp-title"
        >
          Pubblica su KDP
        </h1>
        <p className="font-merienda italic text-lg text-[#5C4F44] mb-10 max-w-2xl">
          File pronti per essere caricati su Amazon Kindle Direct Publishing —
          formato 8.5 × 8.5″, bleed 0.125″, 78 pagine, autrice Elaria Cavanna.
        </p>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-5 md:gap-6 mb-8">
          {FILES.map((f) => (
            <a
              key={f.key}
              href={f.href}
              data-testid={`kdp-${f.key}-btn`}
              className="group bg-white rounded-3xl border border-[#E6D8C8] p-6 transition-all duration-500 hover:-translate-y-1 hover:shadow-[0_12px_36px_rgba(74,63,53,0.08)] block"
            >
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-3 min-w-0">
                  <div
                    className={`w-12 h-12 rounded-2xl flex items-center justify-center text-[#4A3F35] ${
                      f.lang === "it" ? "bg-[#FBF3DD]" : "bg-[#EAF1FA]"
                    }`}
                  >
                    {f.icon}
                  </div>
                  <div className="min-w-0">
                    <h3 className="font-merienda text-xl text-[#4A3F35]">
                      {f.title}
                    </h3>
                    <p className="font-nunito text-sm text-[#8A7969] truncate">
                      {f.desc}
                    </p>
                  </div>
                </div>
                <div className="w-11 h-11 rounded-full bg-[#F5CB5C] flex items-center justify-center text-[#4A3F35] group-hover:bg-[#E5B55A] group-hover:scale-110 transition-all">
                  <Download size={20} />
                </div>
              </div>
            </a>
          ))}
        </div>

        <a
          href={kdpSeoPackUrl()}
          data-testid="kdp-seo-pack-btn"
          className="group block bg-[#4A3F35] hover:bg-[#3B2E25] rounded-3xl p-6 mb-12 transition-all duration-500 hover:-translate-y-1 shadow-[0_4px_20px_rgba(74,63,53,0.15)]"
        >
          <div className="flex items-center justify-between gap-4">
            <div className="flex items-center gap-3 min-w-0">
              <div className="w-12 h-12 rounded-2xl bg-[#F5CB5C] text-[#4A3F35] flex items-center justify-center">
                <Megaphone size={20} />
              </div>
              <div className="min-w-0">
                <h3 className="font-merienda text-xl text-[#FDFBF7]">
                  Marketing SEO Pack · IT + EN
                </h3>
                <p className="font-nunito text-sm text-[#D9CFC2]">
                  Titolo, sottotitolo, 7 keyword backend, descrizione 4000 char,
                  bio autrice, prezzi consigliati, piano lancio 30 giorni
                </p>
              </div>
            </div>
            <div className="w-11 h-11 rounded-full bg-[#F5CB5C] flex items-center justify-center text-[#4A3F35] group-hover:scale-110 transition-all">
              <Download size={20} />
            </div>
          </div>
        </a>

        <section className="bg-[#F4ECE1] border border-[#E6D8C8] rounded-3xl p-7 md:p-9 space-y-5">
          <h2 className="font-merienda text-2xl text-[#4A3F35]">
            Come usare questi file su KDP
          </h2>
          <ol className="font-nunito text-[#5C4F44] space-y-3 list-decimal pl-5">
            <li>
              Vai su{" "}
              <a
                href="https://kdp.amazon.com"
                target="_blank"
                rel="noopener noreferrer"
                className="text-[#D98A6C] underline hover:text-[#A05038]"
              >
                kdp.amazon.com
              </a>{" "}
              e clicca <strong>Create New Title → Paperback</strong>.
            </li>
            <li>
              <strong>Language:</strong> Italiano per l'edizione IT, English
              (US) per la EN. Pubblica come <strong>due libri separati</strong>.
            </li>
            <li>
              <strong>Title:</strong> "Il Ciclo dell'Acqua — Libretto da
              Colorare Waldorf" / "The Water Cycle — A Waldorf Coloring Book".
              <strong> Series:</strong> "I Libretti Waldorf" / "The Waldorf
              Coloring Books".{" "}
              <strong>Author:</strong> Elaria Cavanna.
            </li>
            <li>
              <strong>Print Options:</strong> Black &amp; white interior on{" "}
              <em>White paper</em>, <strong>Trim size 8.5 × 8.5″</strong>,{" "}
              <em>Bleed: Yes</em>, paperback finish glossy o matte (opaco
              consigliato per coloring).
            </li>
            <li>
              <strong>Manuscript:</strong> carica il file{" "}
              <code className="bg-white rounded px-1">kdp-…-interior-…pdf</code>
              .
            </li>
            <li>
              <strong>Cover:</strong> carica il file{" "}
              <code className="bg-white rounded px-1">kdp-…-cover-…pdf</code>{" "}
              (è già combinata fronte + dorso + retro con dorso calcolato per
              78 pagine).
            </li>
            <li>
              <strong>Pricing:</strong> consigliato $7.99–$9.99 (US) / €8.99 (EU)
              per coloring book bambini, royalty 60%.
            </li>
            <li>
              Pubblica! Amazon stamperà on-demand ogni copia.
            </li>
          </ol>

          <div className="border-t border-[#E6D8C8] pt-5 mt-5">
            <h3 className="font-merienda text-lg text-[#4A3F35] mb-2">
              Una nota onesta sul contenuto
            </h3>
            <p className="font-nunito text-sm text-[#5C4F44] leading-relaxed">
              Le illustrazioni sono <strong>line-art Waldorf-style</strong>{" "}
              originali, gentili e adatte ai bambini 4-8 anni. Per la nicchia
              Waldorf su KDP funzionano molto bene. Se in futuro vorrai una{" "}
              <strong>copertina più ricca</strong> (acquerello dipinto a mano,
              più ornamenti), puoi sostituire <em>solo</em> il PDF della cover
              con una versione disegnata da te o da un'illustratrice — il file
              interno resterà perfetto così com'è.
            </p>
          </div>
        </section>
      </main>
    </div>
  );
}
