import React, { useEffect, useRef, useState, useCallback } from "react";
import { useI18n } from "../i18n";
import {
  Brush,
  Eraser,
  PaintBucket,
  Undo2,
  Redo2,
  Trash2,
  Save,
} from "lucide-react";

const PALETTE = [
  "#F5CB5C", // sun gold
  "#E5B55A", // honey
  "#D98A6C", // terracotta
  "#D96C5C", // warm coral
  "#A3B899", // leaf green
  "#6E9A78", // forest green
  "#A9C5E8", // sky blue
  "#5C8FB8", // water blue
  "#927A68", // bark brown
  "#D1A3B8", // dusty rose
  "#F4ECE1", // cream
  "#3B2E25", // soft black
];

const SIZES = [4, 8, 14, 22];

// Hex (#RRGGBB) -> [r,g,b]
const hexToRgb = (hex) => {
  const h = hex.replace("#", "");
  return [
    parseInt(h.substring(0, 2), 16),
    parseInt(h.substring(2, 4), 16),
    parseInt(h.substring(4, 6), 16),
  ];
};

// Flood fill on the color canvas (a 2D context). Stops at outline's
// dark pixels by sampling the outline canvas at the same coordinates.
function floodFill(colorCtx, outlineCtx, x, y, fillRgb) {
  const w = colorCtx.canvas.width;
  const h = colorCtx.canvas.height;
  const colorImg = colorCtx.getImageData(0, 0, w, h);
  const outImg = outlineCtx ? outlineCtx.getImageData(0, 0, w, h) : null;
  const cd = colorImg.data;
  const od = outImg ? outImg.data : null;

  const startIdx = (y * w + x) * 4;
  const targetR = cd[startIdx];
  const targetG = cd[startIdx + 1];
  const targetB = cd[startIdx + 2];
  const targetA = cd[startIdx + 3];

  const [fr, fg, fb] = fillRgb;
  if (targetR === fr && targetG === fg && targetB === fb && targetA === 255) {
    return;
  }

  // Outline darkness threshold: sum of channels < 200 (approx) AND alpha>50 means line
  const isOutline = (idx) => {
    if (!od) return false;
    const r = od[idx];
    const g = od[idx + 1];
    const b = od[idx + 2];
    const a = od[idx + 3];
    return a > 80 && r + g + b < 360;
  };

  const matches = (idx) =>
    cd[idx] === targetR &&
    cd[idx + 1] === targetG &&
    cd[idx + 2] === targetB &&
    cd[idx + 3] === targetA &&
    !isOutline(idx);

  const stack = [[x, y]];
  while (stack.length) {
    const [cx, cy] = stack.pop();
    if (cx < 0 || cy < 0 || cx >= w || cy >= h) continue;
    let nx = cx;
    while (nx >= 0 && matches((cy * w + nx) * 4)) nx--;
    nx++;
    let spanUp = false;
    let spanDown = false;
    while (nx < w && matches((cy * w + nx) * 4)) {
      const idx = (cy * w + nx) * 4;
      cd[idx] = fr;
      cd[idx + 1] = fg;
      cd[idx + 2] = fb;
      cd[idx + 3] = 255;

      if (cy > 0) {
        const upMatch = matches(((cy - 1) * w + nx) * 4);
        if (!spanUp && upMatch) {
          stack.push([nx, cy - 1]);
          spanUp = true;
        } else if (spanUp && !upMatch) {
          spanUp = false;
        }
      }
      if (cy < h - 1) {
        const dnMatch = matches(((cy + 1) * w + nx) * 4);
        if (!spanDown && dnMatch) {
          stack.push([nx, cy + 1]);
          spanDown = true;
        } else if (spanDown && !dnMatch) {
          spanDown = false;
        }
      }
      nx++;
    }
  }
  colorCtx.putImageData(colorImg, 0, 0);
}

export default function ColoringCanvas({ scene, outlineSvgUrl }) {
  const { t } = useI18n();
  const colorRef = useRef(null);   // bottom layer: paint
  const outlineRef = useRef(null); // hidden layer for fill detection (raster outline)
  const overlayRef = useRef(null); // top visible layer: outline SVG drawn as image
  const wrapperRef = useRef(null);
  const [tool, setTool] = useState("brush"); // brush | fill | eraser
  const [color, setColor] = useState(PALETTE[6]);
  const [size, setSize] = useState(8);
  const [drawing, setDrawing] = useState(false);
  const [history, setHistory] = useState([]); // stack of image data
  const [future, setFuture] = useState([]);
  const [savingState, setSavingState] = useState("idle"); // idle | saving | saved
  const [childName, setChildName] = useState("");
  const [season, setSeason] = useState(scene.default_season || "spring");

  useEffect(() => {
    setSeason(scene.default_season || "spring");
  }, [scene.id, scene.default_season]);

  const W = 800;
  const H = 600;

  // Load outline as image into overlay + outline canvas (raster) for fill detection
  useEffect(() => {
    const colorC = colorRef.current;
    const outC = outlineRef.current;
    const overC = overlayRef.current;
    if (!colorC || !outC || !overC) return;
    const cctx = colorC.getContext("2d", { willReadFrequently: true });
    const octx = outC.getContext("2d", { willReadFrequently: true });
    const overctx = overC.getContext("2d");

    cctx.fillStyle = "#FFFFFF";
    cctx.fillRect(0, 0, W, H);
    octx.clearRect(0, 0, W, H);
    overctx.clearRect(0, 0, W, H);

    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => {
      octx.drawImage(img, 0, 0, W, H);
      overctx.drawImage(img, 0, 0, W, H);
      // initial history snapshot
      setHistory([cctx.getImageData(0, 0, W, H)]);
      setFuture([]);
    };
    img.src = outlineSvgUrl;
  }, [outlineSvgUrl]);

  const pushHistory = useCallback(() => {
    const ctx = colorRef.current.getContext("2d");
    const snap = ctx.getImageData(0, 0, W, H);
    setHistory((h) => [...h.slice(-30), snap]);
    setFuture([]);
  }, []);

  const undo = () => {
    setHistory((h) => {
      if (h.length <= 1) return h;
      const newH = h.slice(0, -1);
      const last = h[h.length - 1];
      setFuture((f) => [last, ...f].slice(0, 30));
      const ctx = colorRef.current.getContext("2d");
      ctx.putImageData(newH[newH.length - 1], 0, 0);
      return newH;
    });
  };
  const redo = () => {
    setFuture((f) => {
      if (!f.length) return f;
      const next = f[0];
      setHistory((h) => [...h, next]);
      const ctx = colorRef.current.getContext("2d");
      ctx.putImageData(next, 0, 0);
      return f.slice(1);
    });
  };

  const clearAll = () => {
    pushHistory();
    const ctx = colorRef.current.getContext("2d");
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, W, H);
  };

  const getCanvasCoords = (e) => {
    const rect = colorRef.current.getBoundingClientRect();
    const clientX = e.touches ? e.touches[0].clientX : e.clientX;
    const clientY = e.touches ? e.touches[0].clientY : e.clientY;
    const x = ((clientX - rect.left) / rect.width) * W;
    const y = ((clientY - rect.top) / rect.height) * H;
    return { x: Math.round(x), y: Math.round(y) };
  };

  const handlePointerDown = (e) => {
    e.preventDefault();
    const { x, y } = getCanvasCoords(e);
    const ctx = colorRef.current.getContext("2d");
    pushHistory();

    if (tool === "fill") {
      const octx = outlineRef.current.getContext("2d");
      const rgb =
        tool === "eraser" ? [255, 255, 255] : hexToRgb(color);
      floodFill(ctx, octx, x, y, rgb);
      return;
    }

    setDrawing(true);
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.globalCompositeOperation = "source-over";
    ctx.strokeStyle = tool === "eraser" ? "#FFFFFF" : color;
    ctx.lineWidth = tool === "eraser" ? size * 1.6 : size;
    ctx.beginPath();
    ctx.moveTo(x, y);
    // Soft brush: also draw a dot
    ctx.lineTo(x + 0.01, y + 0.01);
    ctx.stroke();
  };

  const handlePointerMove = (e) => {
    if (!drawing) return;
    e.preventDefault();
    const { x, y } = getCanvasCoords(e);
    const ctx = colorRef.current.getContext("2d");
    ctx.lineTo(x, y);
    ctx.stroke();
  };

  const handlePointerUp = () => {
    if (drawing) setDrawing(false);
  };

  const handleSave = async () => {
    setSavingState("saving");
    try {
      // composite color + outline overlay onto a temp canvas
      const tmp = document.createElement("canvas");
      tmp.width = W;
      tmp.height = H;
      const tctx = tmp.getContext("2d");
      tctx.drawImage(colorRef.current, 0, 0);
      tctx.drawImage(overlayRef.current, 0, 0);
      const dataUrl = tmp.toDataURL("image/png");

      const { saveArtwork } = await import("../api");
      await saveArtwork({
        scene_id: scene.id,
        child_name: childName,
        image_data: dataUrl,
        season,
      });
      setSavingState("saved");
      window.dispatchEvent(new CustomEvent("waldorf:gallery-changed"));
      setTimeout(() => setSavingState("idle"), 1800);
    } catch (e) {
      console.error(e);
      setSavingState("idle");
    }
  };

  return (
    <div className="space-y-5">
      <div
        ref={wrapperRef}
        className="relative w-full bg-white rounded-2xl overflow-hidden border border-[#E6D8C8] shadow-[0_4px_24px_rgba(74,63,53,0.05)]"
        style={{ aspectRatio: `${W}/${H}` }}
        data-testid="canvas-container"
      >
        <canvas
          ref={colorRef}
          width={W}
          height={H}
          className="absolute inset-0 w-full h-full touch-none"
          style={{ cursor: tool === "fill" ? "crosshair" : "crosshair" }}
          onMouseDown={handlePointerDown}
          onMouseMove={handlePointerMove}
          onMouseUp={handlePointerUp}
          onMouseLeave={handlePointerUp}
          onTouchStart={handlePointerDown}
          onTouchMove={handlePointerMove}
          onTouchEnd={handlePointerUp}
          data-testid="color-canvas"
        />
        <canvas
          ref={overlayRef}
          width={W}
          height={H}
          className="absolute inset-0 w-full h-full pointer-events-none"
        />
        {/* hidden raster outline used for fill boundary detection */}
        <canvas
          ref={outlineRef}
          width={W}
          height={H}
          className="hidden"
        />
      </div>

      {/* Toolbar */}
      <div className="bg-[#F4ECE1] rounded-2xl p-4 md:p-5 border border-[#E6D8C8]">
        {/* Color palette */}
        <div className="flex flex-wrap gap-2 md:gap-3 mb-4">
          {PALETTE.map((c) => (
            <button
              key={c}
              onClick={() => {
                setColor(c);
                setTool("brush");
              }}
              data-testid={`color-${c.replace("#", "").toLowerCase()}`}
              className={`w-9 h-9 md:w-10 md:h-10 rounded-full border-2 transition-transform duration-300 hover:scale-110 ${
                color === c && tool !== "eraser"
                  ? "border-[#4A3F35] ring-2 ring-offset-2 ring-[#4A3F35] ring-offset-[#F4ECE1] scale-110"
                  : "border-white"
              }`}
              style={{ backgroundColor: c }}
              aria-label={`color ${c}`}
            />
          ))}
        </div>

        <div className="flex flex-wrap gap-2 md:gap-3 items-center">
          <ToolBtn
            label={t("brush")}
            active={tool === "brush"}
            onClick={() => setTool("brush")}
            icon={<Brush size={18} />}
            testid="tool-brush"
          />
          <ToolBtn
            label={t("fill")}
            active={tool === "fill"}
            onClick={() => setTool("fill")}
            icon={<PaintBucket size={18} />}
            testid="tool-fill"
          />
          <ToolBtn
            label={t("eraser")}
            active={tool === "eraser"}
            onClick={() => setTool("eraser")}
            icon={<Eraser size={18} />}
            testid="tool-eraser"
          />

          <div className="flex items-center gap-1 ml-1">
            {SIZES.map((s) => (
              <button
                key={s}
                onClick={() => setSize(s)}
                data-testid={`size-${s}`}
                className={`w-9 h-9 rounded-full bg-white border-2 flex items-center justify-center transition-transform hover:scale-110 ${
                  size === s ? "border-[#4A3F35]" : "border-[#E6D8C8]"
                }`}
                aria-label={`size ${s}`}
              >
                <span
                  className="block rounded-full bg-[#4A3F35]"
                  style={{ width: Math.min(s, 18), height: Math.min(s, 18) }}
                />
              </button>
            ))}
          </div>

          <div className="flex items-center gap-2 ml-auto">
            <ToolBtn
              label={t("undo")}
              onClick={undo}
              icon={<Undo2 size={18} />}
              testid="tool-undo"
            />
            <ToolBtn
              label={t("redo")}
              onClick={redo}
              icon={<Redo2 size={18} />}
              testid="tool-redo"
            />
            <ToolBtn
              label={t("clear")}
              onClick={clearAll}
              icon={<Trash2 size={18} />}
              testid="tool-clear"
              danger
            />
          </div>
        </div>

        <div className="flex flex-col md:flex-row gap-3 mt-5 items-stretch md:items-center">
          <input
            value={childName}
            onChange={(e) => setChildName(e.target.value)}
            placeholder={t("name")}
            data-testid="child-name-input"
            className="flex-1 bg-white rounded-full px-5 py-2.5 border border-[#E6D8C8] font-nunito text-[#5C4F44] placeholder-[#B5A696] outline-none focus:ring-2 focus:ring-[#F5CB5C]"
          />
          <div className="flex items-center gap-2 bg-white rounded-full border border-[#E6D8C8] px-2 py-1" data-testid="season-picker">
            {[
              { v: "spring", emoji: "✿" },
              { v: "summer", emoji: "☀" },
              { v: "autumn", emoji: "✦" },
              { v: "winter", emoji: "❄" },
            ].map((it) => (
              <button
                key={it.v}
                onClick={() => setSeason(it.v)}
                data-testid={`season-${it.v}`}
                title={t(it.v)}
                className={`w-9 h-9 rounded-full flex items-center justify-center text-base font-nunito font-bold transition-all duration-300 ${
                  season === it.v
                    ? "bg-[#F5CB5C] text-[#4A3F35] scale-110"
                    : "text-[#8A7969] hover:bg-[#F4ECE1]"
                }`}
              >
                {it.emoji}
              </button>
            ))}
          </div>
          <button
            onClick={handleSave}
            disabled={savingState === "saving"}
            data-testid="save-artwork-btn"
            className={`flex items-center justify-center gap-2 px-6 py-2.5 rounded-full font-nunito font-bold transition-all duration-300 ${
              savingState === "saved"
                ? "bg-[#A3B899] text-white"
                : "bg-[#F5CB5C] text-[#4A3F35] hover:bg-[#E5B55A] hover:scale-[1.02]"
            }`}
          >
            <Save size={18} />
            {savingState === "saved" ? t("saved") : t("save")}
          </button>
        </div>
      </div>
    </div>
  );
}

function ToolBtn({ label, onClick, active, icon, testid, danger }) {
  return (
    <button
      onClick={onClick}
      data-testid={testid}
      className={`flex items-center gap-2 px-4 py-2 rounded-full font-nunito font-semibold text-sm transition-all duration-300 hover:scale-[1.03] border ${
        active
          ? "bg-[#4A3F35] text-[#FDFBF7] border-[#4A3F35]"
          : danger
          ? "bg-white text-[#D96C5C] border-[#E6D8C8] hover:bg-[#FBEAE5]"
          : "bg-white text-[#4A3F35] border-[#E6D8C8] hover:bg-[#F9F3EA]"
      }`}
    >
      {icon}
      <span className="hidden sm:inline">{label}</span>
    </button>
  );
}
