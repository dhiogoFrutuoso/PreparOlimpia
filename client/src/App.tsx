import { BrowserRouter, Navigate, Route, Routes, useParams } from "react-router-dom";
import { ComingSoonPage } from "./components/common/ComingSoonPage";
import { AppShell } from "./components/layout/AppShell";
import { MATEMATICA_TOPICOS } from "./config/navigation";
import { AuthProvider } from "./context/AuthContext";
import { AstronomiaHubPage } from "./pages/atividades/AstronomiaHubPage";
import { AtividadesHubPage } from "./pages/atividades/AtividadesHubPage";
import { ConteudosListPage } from "./pages/atividades/ConteudosListPage";
import { MatematicaHubPage } from "./pages/atividades/MatematicaHubPage";
import { OlimpiadasAtividadesPage } from "./pages/atividades/OlimpiadasAtividadesPage";
import { AuthPage } from "./pages/AuthPage";
import { ContatoPage } from "./pages/ContatoPage";
import { LandingPage } from "./pages/home/LandingPage";
import { OlimpiadasCatalogPage } from "./pages/olimpiadas/OlimpiadasCatalogPage";
import { OlympiadPage } from "./pages/OlympiadPage";
import { QuestionsPage } from "./pages/QuestionsPage";
import { SobrePage } from "./pages/SobrePage";
import { TrilhasHubPage } from "./pages/trilhas/TrilhasHubPage";

function TopicoPreviewRoute() {
  const { topico } = useParams<{ topico: string }>();
  const found = MATEMATICA_TOPICOS.find((item) => item.slug === topico);
  const label = found?.label || "Conteúdo de Matemática";

  return (
    <ComingSoonPage
      title={label}
      description={
        found?.description ||
        "Estudo direcionado reunindo resumo, questões filtradas e videoaulas gratuitas."
      }
      icon="layers"
      plannedFeatures={[
        `Resumo objetivo dos conceitos principais de ${label}.`,
        "Questões autorais filtradas por dificuldade e nível de prova.",
        "Videoaulas e cursos gratuitos selecionados para reforçar o tema.",
        "Indicador de progresso por tópico.",
      ]}
      breadcrumbs={[
        { label: "Início", to: "/" },
        { label: "Atividades", to: "/atividades" },
        { label: "Matemática", to: "/atividades/matematica" },
        { label: "Conteúdos específicos", to: "/atividades/matematica/conteudos" },
        { label },
      ]}
      backTo="/atividades/matematica/conteudos"
      backLabel="Voltar para Conteúdos"
    />
  );
}

export function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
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
            <Route
              path="/olimpiadas/oba"
              element={
                <ComingSoonPage
                  title="OBA — Astronomia e Astronáutica"
                  description="Guia completo da Olimpíada Brasileira de Astronomia e Astronáutica com níveis oficiais e links de provas anteriores."
                  icon="star"
                  plannedFeatures={[
                    "Explicação dos níveis oficiais da OBA.",
                    "Acesso direto às provas anteriores e gabaritos oficiais.",
                    "Dicas de preparação e checklist salvo na sua conta.",
                    "Integração com as atividades de Astronomia.",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Olimpíadas", to: "/olimpiadas" },
                    { label: "OBA" },
                  ]}
                  backTo="/olimpiadas"
                  backLabel="Voltar para Olimpíadas"
                />
              }
            />
            <Route
              path="/olimpiadas/obafog"
              element={
                <ComingSoonPage
                  title="OBAFOG — Olimpíada Brasileira de Foguetes"
                  description="Espaço dedicado à OBAFOG com informações das etapas, regulamento oficial e orientações de preparo."
                  icon="rocket"
                  plannedFeatures={[
                    "Resumo das categorias e níveis da OBAFOG.",
                    "Links diretos para regulamentos e materiais oficiais.",
                    "Dicas de preparação e checklist de acompanhamento.",
                    "Atividades e revisões relacionadas.",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Olimpíadas", to: "/olimpiadas" },
                    { label: "OBAFOG" },
                  ]}
                  backTo="/olimpiadas"
                  backLabel="Voltar para Olimpíadas"
                />
              }
            />

            {/* Atividades */}
            <Route path="/atividades" element={<AtividadesHubPage />} />
            <Route path="/atividades/matematica" element={<MatematicaHubPage />} />
            <Route path="/atividades/matematica/conteudos" element={<ConteudosListPage />} />
            <Route
              path="/atividades/matematica/conteudos/:topico"
              element={<TopicoPreviewRoute />}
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
            <Route
              path="/atividades/astronomia/oba"
              element={
                <ComingSoonPage
                  title="Atividades da OBA"
                  description="Seção dedicada a questões, revisões e temas frequentes da Olimpíada Brasileira de Astronomia e Astronáutica."
                  icon="star"
                  plannedFeatures={[
                    "Listas separadas por nível de ensino.",
                    "Revisões de conceitos de astronomia e astronáutica.",
                    "Acesso rápido aos links oficiais de provas antigas.",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Atividades", to: "/atividades" },
                    { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
                    { label: "OBA" },
                  ]}
                  backTo="/atividades/astronomia"
                  backLabel="Voltar para Astronomia"
                />
              }
            />
            <Route
              path="/atividades/astronomia/obafog"
              element={
                <ComingSoonPage
                  title="Atividades da OBAFOG"
                  description="Desafios, guias de preparo e materiais voltados para a Olimpíada Brasileira de Foguetes."
                  icon="rocket"
                  plannedFeatures={[
                    "Roteiros de estudo e revisão dos conceitos físicos aplicados.",
                    "Checklist de preparação para as etapas.",
                    "Links oficiais de referência.",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Atividades", to: "/atividades" },
                    { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
                    { label: "OBAFOG" },
                  ]}
                  backTo="/atividades/astronomia"
                  backLabel="Voltar para Astronomia"
                />
              }
            />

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
            <Route
              path="/perfil"
              element={
                <ComingSoonPage
                  title="Meu Perfil"
                  description="Área reunindo seu progresso, selos conquistados, histórico e preferências de privacidade."
                  icon="award"
                  plannedFeatures={[
                    "Resumo de trilhas, questões resolvidas e checklists.",
                    "Selos e conquistas desbloqueadas.",
                    "Gerenciamento de dados e exclusão de conta (LGPD).",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Meu perfil" },
                  ]}
                  backTo="/"
                  backLabel="Voltar ao Início"
                />
              }
            />
            <Route path="/sobre" element={<SobrePage />} />
            <Route path="/contato" element={<ContatoPage />} />
            <Route
              path="/privacidade"
              element={
                <ComingSoonPage
                  title="Política de Privacidade"
                  description="Transparência sobre dados, cookies, armazenamento local e direitos do titular (LGPD)."
                  icon="shield"
                  plannedFeatures={[
                    "Detalhamento de quais dados são coletados e por quê.",
                    "Uso de cookies/localStorage essenciais e opcionais.",
                    "Canal direto para alteração, exportação ou exclusão de dados.",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Privacidade" },
                  ]}
                  backTo="/"
                  backLabel="Voltar ao Início"
                />
              }
            />
            <Route
              path="/termos"
              element={
                <ComingSoonPage
                  title="Termos de Uso"
                  description="Regras de uso gratuito da plataforma, direitos autorais e conduta."
                  icon="info"
                  plannedFeatures={[
                    "Condições de uso gratuito e sem fins comerciais.",
                    "Política de links oficiais e questões autorais.",
                    "Regras de boa convivência para futuras áreas de comunidade.",
                  ]}
                  breadcrumbs={[
                    { label: "Início", to: "/" },
                    { label: "Termos de uso" },
                  ]}
                  backTo="/"
                  backLabel="Voltar ao Início"
                />
              }
            />

            {/* Redirecionamentos de compatibilidade */}
            <Route path="/nivel-1" element={<Navigate to="/olimpiadas/mandacaru" replace />} />
            <Route path="/nivel-2" element={<Navigate to="/olimpiadas/canguru" replace />} />
            <Route path="/nivel-3" element={<Navigate to="/olimpiadas" replace />} />
            <Route path="/obmep" element={<Navigate to="/olimpiadas/obmep" replace />} />
            <Route path="/obm" element={<Navigate to="/olimpiadas/obm" replace />} />
            <Route path="/questoes" element={<Navigate to="/atividades/matematica/mistos" replace />} />

            {/* Fallback */}
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}
