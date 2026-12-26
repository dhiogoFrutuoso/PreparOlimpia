import { lazy, Suspense } from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { AppErrorBoundary } from "./components/common/AppErrorBoundary";
import { ComingSoonPage } from "./components/common/ComingSoonPage";
import { RouteMeta } from "./components/common/RouteMeta";
import { AppShell } from "./components/layout/AppShell";
import { AuthProvider } from "./context/AuthContext";
import { LandingPage } from "./pages/home/LandingPage";
import { NotFoundPage } from "./pages/NotFoundPage";

// Rotas secundárias carregadas sob demanda para reduzir o bundle inicial.
// QuestionsPage em especial isola o KaTeX (JS, CSS e fontes) em um chunk próprio.
const TrilhasHubPage = lazy(() =>
  import("./pages/trilhas/TrilhasHubPage").then((m) => ({ default: m.TrilhasHubPage }))
);
const OlimpiadasCatalogPage = lazy(() =>
  import("./pages/olimpiadas/OlimpiadasCatalogPage").then((m) => ({
    default: m.OlimpiadasCatalogPage,
  }))
);
const OlympiadPage = lazy(() =>
  import("./pages/OlympiadPage").then((m) => ({ default: m.OlympiadPage }))
);
const PastExamsPage = lazy(() =>
  import("./pages/olimpiadas/PastExamsPage").then((m) => ({ default: m.PastExamsPage }))
);
const AtividadesHubPage = lazy(() =>
  import("./pages/atividades/AtividadesHubPage").then((m) => ({
    default: m.AtividadesHubPage,
  }))
);
const MatematicaHubPage = lazy(() =>
  import("./pages/atividades/MatematicaHubPage").then((m) => ({
    default: m.MatematicaHubPage,
  }))
);
const ConteudosListPage = lazy(() =>
  import("./pages/atividades/ConteudosListPage").then((m) => ({
    default: m.ConteudosListPage,
  }))
);
const ConteudoTopicPage = lazy(() =>
  import("./pages/atividades/ConteudoTopicPage").then((m) => ({
    default: m.ConteudoTopicPage,
  }))
);
const QuestionsPage = lazy(() =>
  import("./pages/QuestionsPage").then((m) => ({ default: m.QuestionsPage }))
);
const OlimpiadasAtividadesPage = lazy(() =>
  import("./pages/atividades/OlimpiadasAtividadesPage").then((m) => ({
    default: m.OlimpiadasAtividadesPage,
  }))
);
const AstronomiaHubPage = lazy(() =>
  import("./pages/atividades/AstronomiaHubPage").then((m) => ({
    default: m.AstronomiaHubPage,
  }))
);
const ObaAtividadesPage = lazy(() =>
  import("./pages/atividades/ObaAtividadesPage").then((m) => ({
    default: m.ObaAtividadesPage,
  }))
);
const ObaTopicPage = lazy(() =>
  import("./pages/atividades/ObaTopicPage").then((m) => ({ default: m.ObaTopicPage }))
);
const ObafogAtividadesPage = lazy(() =>
  import("./pages/atividades/ObafogAtividadesPage").then((m) => ({
    default: m.ObafogAtividadesPage,
  }))
);
const AuthPage = lazy(() =>
  import("./pages/AuthPage").then((m) => ({ default: m.AuthPage }))
);
const PerfilPage = lazy(() =>
  import("./pages/PerfilPage").then((m) => ({ default: m.PerfilPage }))
);
const AdminPage = lazy(() =>
  import("./pages/AdminPage").then((m) => ({ default: m.AdminPage }))
);
const ForgotPasswordPage = lazy(() =>
  import("./pages/ForgotPasswordPage").then((m) => ({
    default: m.ForgotPasswordPage,
  }))
);
const ResetPasswordPage = lazy(() =>
  import("./pages/ResetPasswordPage").then((m) => ({
    default: m.ResetPasswordPage,
  }))
);
const VerifyEmailPage = lazy(() =>
  import("./pages/VerifyEmailPage").then((m) => ({ default: m.VerifyEmailPage }))
);
const SobrePage = lazy(() =>
  import("./pages/SobrePage").then((m) => ({ default: m.SobrePage }))
);
const ContatoPage = lazy(() =>
  import("./pages/ContatoPage").then((m) => ({ default: m.ContatoPage }))
);
const PrivacidadePage = lazy(() =>
  import("./pages/PrivacidadePage").then((m) => ({ default: m.PrivacidadePage }))
);
const TermosPage = lazy(() =>
  import("./pages/TermosPage").then((m) => ({ default: m.TermosPage }))
);

function RouteLoadingFallback() {
  return (
    <section
      className="route-loading-fallback"
      role="status"
      aria-live="polite"
      aria-label="Carregando conteúdo da página"
    >
      <div className="route-loading-bar" aria-hidden="true" />
      <p>Carregando página...</p>
    </section>
  );
}

export function App() {
  return (
    <AppErrorBoundary>
      <AuthProvider>
        <BrowserRouter>
          <RouteMeta />
          <Suspense fallback={<RouteLoadingFallback />}>
            <Routes>
              <Route element={<AppShell />}>
                {/* Landing */}
                <Route path="/" element={<LandingPage />} />

                {/* Trilhas de Estudo */}
                <Route path="/trilhas" element={<TrilhasHubPage />} />
                <Route
                  path="/trilhas/todas"
                  element={
                    <ComingSoonPage
                      title="Todas as Trilhas"
                      description="Catálogo completo de rotas de estudo anuais para olimpíadas, ENEM, vestibulares e concursos."
                      icon="compass"
                      plannedFeatures={[
                        "Trilhas para OBMEP, Mandacaru, Canguru e OBM.",
                        "Trilhas de Matemática para ENEM, Vestibulares e Concursos.",
                        "Trilhas dedicadas para OBA e OBAFOG.",
                        "Divisão semanal/por módulos com teoria, questões e simulados.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Trilhas", to: "/trilhas" },
                        { label: "Todas as trilhas" },
                      ]}
                      backTo="/trilhas"
                      backLabel="Voltar para Trilhas"
                    />
                  }
                />
                <Route
                  path="/trilhas/minhas"
                  element={
                    <ComingSoonPage
                      title="Minhas Trilhas"
                      description="Seu painel pessoal para acompanhar progresso e retomar exatamente de onde parou."
                      icon="bookmark"
                      plannedFeatures={[
                        "Lista das trilhas iniciadas e percentual concluído.",
                        "Atalho rápido para a próxima aula ou lista de exercícios.",
                        "Histórico de metas e revisão de pontos fracos.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Trilhas", to: "/trilhas" },
                        { label: "Minhas trilhas" },
                      ]}
                      backTo="/trilhas"
                      backLabel="Voltar para Trilhas"
                    />
                  }
                />
                <Route
                  path="/trilhas/metas"
                  element={
                    <ComingSoonPage
                      title="Metas e Selos"
                      description="Sistema de motivação com metas semanais, constância e conquistas por trilha concluída."
                      icon="award"
                      plannedFeatures={[
                        "Sequência de dias estudados (streak).",
                        "Selos por concluir módulos e simulados.",
                        "Objetivos semanais ajustáveis para estudar pelo celular.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Trilhas", to: "/trilhas" },
                        { label: "Metas e selos" },
                      ]}
                      backTo="/trilhas"
                      backLabel="Voltar para Trilhas"
                    />
                  }
                />

                {/* Olimpíadas */}
                <Route path="/olimpiadas" element={<OlimpiadasCatalogPage />} />
                <Route path="/olimpiadas/mandacaru" element={<OlympiadPage slug="mandacaru" />} />
                <Route path="/olimpiadas/canguru" element={<OlympiadPage slug="canguru" />} />
                <Route path="/olimpiadas/obmep" element={<OlympiadPage slug="obmep" />} />
                <Route path="/olimpiadas/obm" element={<OlympiadPage slug="obm" />} />
                <Route path="/olimpiadas/oba" element={<OlympiadPage slug="oba" />} />
                <Route path="/olimpiadas/obafog" element={<OlympiadPage slug="obafog" />} />
                <Route path="/olimpiadas/:slug/provas" element={<PastExamsPage />} />

                {/* Atividades */}
                <Route path="/atividades" element={<AtividadesHubPage />} />
                <Route path="/atividades/matematica" element={<MatematicaHubPage />} />
                <Route path="/atividades/matematica/conteudos" element={<ConteudosListPage />} />
                <Route
                  path="/atividades/matematica/conteudos/:slug"
                  element={<ConteudoTopicPage />}
                />
                <Route path="/atividades/matematica/mistos" element={<QuestionsPage />} />
                <Route
                  path="/atividades/matematica/olimpiadas"
                  element={<OlimpiadasAtividadesPage />}
                />
                <Route
                  path="/atividades/matematica/enem"
                  element={
                    <ComingSoonPage
                      title="Matemática para o ENEM"
                      description="Treino direcionado ao estilo, interpretação e competências mais cobradas em Matemática no ENEM."
                      icon="graduation"
                      plannedFeatures={[
                        "Questões autorais no estilo do ENEM.",
                        "Filtros por assunto (funções, estatística, geometria, probabilidade).",
                        "Links oficiais para provas e gabaritos anteriores.",
                        "Dicas de gestão de tempo para prova longa.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Atividades", to: "/atividades" },
                        { label: "Matemática", to: "/atividades/matematica" },
                        { label: "ENEM" },
                      ]}
                      backTo="/atividades/matematica"
                      backLabel="Voltar para Matemática"
                    />
                  }
                />
                <Route
                  path="/atividades/matematica/vestibulares"
                  element={
                    <ComingSoonPage
                      title="Matemática para Vestibulares"
                      description="Listas e revisões focadas em Matemática para os principais vestibulares do país."
                      icon="fileCheck"
                      plannedFeatures={[
                        "Exercícios separados por tema e dificuldade.",
                        "Questões inéditas inspiradas no nível de vestibulares.",
                        "Recomendações de revisão e resoluções comentadas.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Atividades", to: "/atividades" },
                        { label: "Matemática", to: "/atividades/matematica" },
                        { label: "Vestibulares" },
                      ]}
                      backTo="/atividades/matematica"
                      backLabel="Voltar para Matemática"
                    />
                  }
                />
                <Route
                  path="/atividades/matematica/concursos"
                  element={
                    <ComingSoonPage
                      title="Matemática para Concursos"
                      description="Atividades de Matemática e raciocínio lógico voltadas para provas de concursos."
                      icon="briefcase"
                      plannedFeatures={[
                        "Treino de porcentagem, regra de três, juros, lógica e probabilidade.",
                        "Questões de múltipla escolha com resolução passo a passo.",
                        "Filtros por dificuldade e tempo de resolução.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Atividades", to: "/atividades" },
                        { label: "Matemática", to: "/atividades/matematica" },
                        { label: "Concursos" },
                      ]}
                      backTo="/atividades/matematica"
                      backLabel="Voltar para Matemática"
                    />
                  }
                />

                {/* Atividades — Astronomia e Foguetes */}
                <Route path="/atividades/astronomia" element={<AstronomiaHubPage />} />
                <Route path="/atividades/astronomia/oba" element={<ObaAtividadesPage />} />
                <Route path="/atividades/astronomia/oba/:slug" element={<ObaTopicPage />} />
                <Route path="/atividades/astronomia/obafog" element={<ObafogAtividadesPage />} />

                {/* Recursos extras */}
                <Route
                  path="/atividades/simulados"
                  element={
                    <ComingSoonPage
                      title="Simulados"
                      description="Treinos cronometrados para simular a experiência real de prova e medir sua evolução."
                      icon="clock"
                      plannedFeatures={[
                        "Simulados por olimpíada ou mistos.",
                        "Cronômetro e resumo de desempenho ao final.",
                        "Histórico de tentativas na sua conta.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Atividades", to: "/atividades" },
                        { label: "Simulados" },
                      ]}
                      backTo="/atividades"
                      backLabel="Voltar para Atividades"
                    />
                  }
                />
                <Route
                  path="/atividades/videoaulas"
                  element={
                    <ComingSoonPage
                      title="Videoaulas e Cursos Gratuitos"
                      description="Curadoria organizada de aulas e cursos gratuitos externos por assunto, nível e prova."
                      icon="play"
                      plannedFeatures={[
                        "Recomendações filtráveis por conteúdo e dificuldade.",
                        "Links diretos para plataformas gratuitas com crédito aos autores.",
                        "Opção de marcar aulas como assistidas ou salvas.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Atividades", to: "/atividades" },
                        { label: "Videoaulas e cursos" },
                      ]}
                      backTo="/atividades"
                      backLabel="Voltar para Atividades"
                    />
                  }
                />

                {/* Comunidade */}
                <Route
                  path="/comunidade/ranking"
                  element={
                    <ComingSoonPage
                      title="Ranking Geral"
                      description="Acompanhe a evolução geral e semanal para manter a motivação nos estudos."
                      icon="barChart"
                      plannedFeatures={[
                        "Ranking semanal e geral baseado em progresso real.",
                        "Opção de apelido para privacidade dos estudantes.",
                        "Filtros por categoria ou trilha.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Ranking geral" },
                      ]}
                      backTo="/"
                      backLabel="Voltar ao Início"
                    />
                  }
                />
                <Route
                  path="/comunidade/salas"
                  element={
                    <ComingSoonPage
                      title="Salas de Estudo"
                      description="Crie salas privadas com amigos para treinar juntos e acompanhar placares internos."
                      icon="users"
                      plannedFeatures={[
                        "Convite rápido por código ou link.",
                        "Desafios e metas semanais dentro da sala.",
                        "Placar amigável exclusivo do grupo.",
                      ]}
                      breadcrumbs={[
                        { label: "Início", to: "/" },
                        { label: "Salas de estudo" },
                      ]}
                      backTo="/"
                      backLabel="Voltar ao Início"
                    />
                  }
                />

                {/* Conta & Institucional */}
                <Route path="/entrar" element={<AuthPage />} />
                <Route path="/esqueci-senha" element={<ForgotPasswordPage />} />
                <Route path="/redefinir-senha" element={<ResetPasswordPage />} />
                <Route path="/verificar-email" element={<VerifyEmailPage />} />
                <Route path="/perfil" element={<PerfilPage />} />
                <Route path="/admin" element={<AdminPage />} />
                <Route path="/sobre" element={<SobrePage />} />
                <Route path="/contato" element={<ContatoPage />} />
                <Route path="/privacidade" element={<PrivacidadePage />} />
                <Route path="/termos" element={<TermosPage />} />

                {/* Redirecionamentos de compatibilidade */}
                <Route path="/nivel-1" element={<Navigate to="/olimpiadas/mandacaru" replace />} />
                <Route path="/nivel-2" element={<Navigate to="/olimpiadas/canguru" replace />} />
                <Route path="/nivel-3" element={<Navigate to="/olimpiadas" replace />} />
                <Route path="/obmep" element={<Navigate to="/olimpiadas/obmep" replace />} />
                <Route path="/obm" element={<Navigate to="/olimpiadas/obm" replace />} />
                <Route path="/questoes" element={<Navigate to="/atividades/matematica/mistos" replace />} />

                {/* Página 404 dedicada */}
                <Route path="*" element={<NotFoundPage />} />
              </Route>
            </Routes>
          </Suspense>
        </BrowserRouter>
      </AuthProvider>
    </AppErrorBoundary>
  );
}
