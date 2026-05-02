import React, { useEffect, useState } from "react";
import "@/App.css";
import { I18nProvider } from "./i18n";
import { fetchScenes } from "./api";
import CoverPage from "./components/CoverPage";
import SceneList from "./components/SceneList";
import ColoringView from "./components/ColoringView";
import GalleryView from "./components/GalleryView";
import SeasonalDiaryView from "./components/SeasonalDiaryView";
import KdpPublishView from "./components/KdpPublishView";

function AppInner() {
  const [view, setView] = useState("cover"); // cover | scenes | coloring | gallery
  const [scenes, setScenes] = useState([]);
  const [activeScene, setActiveScene] = useState(null);

  useEffect(() => {
    fetchScenes()
      .then(setScenes)
      .catch((e) => console.error("fetchScenes failed", e));
  }, []);

  const goColoring = (scene) => {
    setActiveScene(scene);
    setView("coloring");
    window.scrollTo(0, 0);
  };

  if (view === "cover") {
    return (
      <CoverPage
        sceneCount={scenes.length || 12}
        onStart={() => setView("scenes")}
        onGallery={() => setView("gallery")}
        onDiary={() => setView("diary")}
        onKdp={() => setView("kdp")}
      />
    );
  }
  if (view === "scenes") {
    return (
      <SceneList
        scenes={scenes}
        onPick={goColoring}
        onBack={() => setView("cover")}
        onGallery={() => setView("gallery")}
        onDiary={() => setView("diary")}
      />
    );
  }
  if (view === "coloring" && activeScene) {
    return (
      <ColoringView
        scene={activeScene}
        scenes={scenes}
        onBack={() => setView("scenes")}
        onSwitchScene={goColoring}
      />
    );
  }
  if (view === "gallery") {
    return <GalleryView onBack={() => setView("cover")} onDiary={() => setView("diary")} />;
  }
  if (view === "diary") {
    return <SeasonalDiaryView onBack={() => setView("cover")} />;
  }
  if (view === "kdp") {
    return <KdpPublishView onBack={() => setView("cover")} />;
  }
  return null;
}

function App() {
  return (
    <I18nProvider>
      <div className="App">
        <AppInner />
      </div>
    </I18nProvider>
  );
}

export default App;
