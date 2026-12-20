import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { Layout } from "./components/Layout";
import { AuthProvider } from "./context/AuthContext";
import { AuthPage } from "./pages/AuthPage";
import { ContatoPage } from "./pages/ContatoPage";
import { HomePage } from "./pages/HomePage";
import { Nivel3Page } from "./pages/Nivel3Page";
import { OlympiadPage } from "./pages/OlympiadPage";
import { QuestionsPage } from "./pages/QuestionsPage";
import { SobrePage } from "./pages/SobrePage";

export function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route element={<Layout />}>
            <Route path="/" element={<HomePage />} />
            <Route path="/nivel-1" element={<OlympiadPage slug="mandacaru" />} />
            <Route path="/nivel-2" element={<OlympiadPage slug="canguru" />} />
            <Route path="/nivel-3" element={<Nivel3Page />} />
            <Route path="/obmep" element={<OlympiadPage slug="obmep" />} />
            <Route path="/obm" element={<OlympiadPage slug="obm" />} />
            <Route path="/questoes" element={<QuestionsPage />} />
            <Route path="/sobre" element={<SobrePage />} />
            <Route path="/contato" element={<ContatoPage />} />
            <Route path="/entrar" element={<AuthPage />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}
