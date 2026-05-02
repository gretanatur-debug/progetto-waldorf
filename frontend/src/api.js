import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
export const API = `${BACKEND_URL}/api`;

export const api = axios.create({ baseURL: API });

export const fetchScenes = () => api.get("/scenes").then((r) => r.data);
export const outlineUrl = (id) => `${API}/scenes/${id}/outline`;
export const watercolorUrl = (id) => `${API}/scenes/${id}/watercolor`;
export const requestWatercolor = (id) =>
  api.post(`/scenes/${id}/generate-watercolor`).then((r) => r.data);
export const fetchGallery = () => api.get("/gallery").then((r) => r.data);
export const saveArtwork = (payload) =>
  api.post("/gallery", payload).then((r) => r.data);
export const deleteArtwork = (id) =>
  api.delete(`/gallery/${id}`).then((r) => r.data);
export const pdfUrl = (lang) => `${API}/pdf?lang=${lang}`;
export const fetchSeasonalDiary = () =>
  api.get("/seasonal-diary").then((r) => r.data);
export const diaryPdfUrl = (lang) => `${API}/seasonal-diary/pdf?lang=${lang}`;
export const kdpInteriorUrl = (lang) => `${API}/kdp/interior?lang=${lang}`;
export const kdpCoverUrl = (lang) => `${API}/kdp/cover?lang=${lang}`;
export const kdpSeoPackUrl = () => `${API}/kdp/seo-pack`;
