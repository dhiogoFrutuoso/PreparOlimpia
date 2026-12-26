import { useCallback, useEffect, useState } from "react";
import {
  LuArchive,
  LuBookOpen,
  LuMail,
  LuShieldAlert,
  LuUser,
} from "react-icons/lu";
import { Link } from "react-router-dom";
import { AdminArchiveTab } from "../components/admin/AdminArchiveTab";
import { AdminContactsTab } from "../components/admin/AdminContactsTab";
import { AdminQuestionsTab } from "../components/admin/AdminQuestionsTab";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { useAuth } from "../context/AuthContext";
import { api } from "../lib/api";
import type { AdminOverviewResponse } from "../types";

type AdminTab = "questoes" | "acervo" | "mensagens";

export function AdminPage() {
  const { user, loading } = useAuth();
  const [activeTab, setActiveTab] = useState<AdminTab>("questoes");
  const [overview, setOverview] = useState<AdminOverviewResponse | null>(null);
  const [overviewError, setOverviewError] = useState("");

  const isAdmin = Boolean(user && user.role === "admin");

  const loadOverview = useCallback(async () => {
    if (!isAdmin) return;
    try {
      const data = await api.adminGetOverview();
      setOverview(data);
      setOverviewError("");
    } catch (err) {
      setOverviewError(
        err instanceof Error ? err.message : "Não foi possível carregar o resumo."
      );
    }
  }, [isAdmin]);

  useEffect(() => {
    void loadOverview();
  }, [loadOverview]);

  if (loading) {
    return (
      <section className="view active editorial-section" aria-labelledby="admin-title">
        <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Administração" }]} />
        <header className="page-intro">
          <h1 id="admin-title">Painel Administrativo</h1>
          <p>Verificando permissões da sua sessão...</p>
        </header>
      </section>
    );
  }

  if (!user) {
    return (
      <section className="view active editorial-section" aria-labelledby="admin-title">
        <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Administração" }]} />
        <header className="page-intro">
          <h1 id="admin-title">Acesso restrito</h1>
          <p>
            Esta área é exclusiva para contas administrativas. Faça login com uma conta
            autorizada para continuar.
          </p>
        </header>
        <div className="state-band">
          <LuShieldAlert className="admin-guard-icon" aria-hidden="true" />
          <h2 className="state-heading">Sessão necessária</h2>
          <p>
            Estudantes podem continuar usando o banco de questões e o acervo de provas
            normalmente sem acessar o painel.
          </p>
          <div className="state-actions">
            <Link to="/entrar" className="btn-gold">
              <LuUser className="inline-icon" aria-hidden="true" />
              <span>Ir para login</span>
            </Link>
            <Link to="/" className="btn-outline-light">
              Voltar ao início
            </Link>
          </div>
        </div>
      </section>
    );
  }

  if (user.role !== "admin") {
    return (
      <section className="view active editorial-section" aria-labelledby="admin-title">
        <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Administração" }]} />
        <header className="page-intro">
          <h1 id="admin-title">Permissão insuficiente</h1>
          <p>
            A conta conectada ({user.email}) possui perfil de estudante e não tem
            permissão para acessar o painel administrativo.
          </p>
        </header>
        <div className="state-band">
          <LuShieldAlert className="admin-guard-icon" aria-hidden="true" />
          <h2 className="state-heading">Área restrita a administradores</h2>
          <p>
            Todas as rotas de administração também são validadas no servidor por papel
            de acesso.
          </p>
          <div className="state-actions">
            <Link to="/perfil" className="btn-gold">
              Ir para meu perfil
            </Link>
            <Link to="/atividades/matematica/mistos" className="btn-outline-light">
              Ir para questões
            </Link>
          </div>
        </div>
      </section>
    );
  }

  return (
    <section className="view active editorial-section" aria-labelledby="admin-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Perfil", to: "/perfil" },
          { label: "Painel administrativo" },
        ]}
      />

      <header className="page-intro admin-header-intro">
        <div>
          <h1 id="admin-title">Painel Administrativo</h1>
          <p>
            Gerencie questões autorais, provas oficiais, mapeamento por subtópico e
            mensagens recebidas pelo formulário de contato.
          </p>
        </div>
        <Link to="/atividades/matematica/mistos" className="btn-outline-light">
          Ver banco público
        </Link>
      </header>

      {overview && (
        <div
          className="paper-band compact-band admin-overview-band"
          role="region"
          aria-label="Resumo administrativo"
        >
          <div className="profile-stats-strip">
            <div className="profile-stat">
              <span className="profile-stat-value">
                {overview.questions.published}
              </span>
              <span className="profile-stat-label">
                Questões publicadas ({overview.questions.draft} rasc. ·{" "}
                {overview.questions.deleted} arq.)
              </span>
            </div>
            <div className="profile-stat">
              <span className="profile-stat-value">{overview.pastExams}</span>
              <span className="profile-stat-label">Provas oficiais</span>
            </div>
            <div className="profile-stat">
              <span className="profile-stat-value">{overview.examTags}</span>
              <span className="profile-stat-label">Questões mapeadas</span>
            </div>
            <div className="profile-stat">
              <span className="profile-stat-value">{overview.contacts.new}</span>
              <span className="profile-stat-label">
                Mensagens novas ({overview.contacts.inReview} em análise)
              </span>
            </div>
          </div>
        </div>
      )}

      {overviewError && (
        <p className="profile-feedback is-error" role="alert">
          {overviewError}
        </p>
      )}

      <nav className="admin-tabs" role="tablist" aria-label="Seções do painel">
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "questoes"}
          className={`admin-tab-btn${activeTab === "questoes" ? " active" : ""}`}
          onClick={() => setActiveTab("questoes")}
        >
          <LuBookOpen className="inline-icon" aria-hidden="true" />
          <span>Questões autorais</span>
        </button>

        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "acervo"}
          className={`admin-tab-btn${activeTab === "acervo" ? " active" : ""}`}
          onClick={() => setActiveTab("acervo")}
        >
          <LuArchive className="inline-icon" aria-hidden="true" />
          <span>Provas e tags</span>
        </button>

        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "mensagens"}
          className={`admin-tab-btn${activeTab === "mensagens" ? " active" : ""}`}
          onClick={() => setActiveTab("mensagens")}
        >
          <LuMail className="inline-icon" aria-hidden="true" />
          <span>
            Mensagens
            {overview && overview.contacts.new > 0 ? ` (${overview.contacts.new})` : ""}
          </span>
        </button>
      </nav>

      <div className="admin-tab-panel" role="tabpanel">
        {activeTab === "questoes" && (
          <AdminQuestionsTab
            cloudinaryConfigured={Boolean(overview?.cloudinaryConfigured)}
            onDataChange={loadOverview}
          />
        )}
        {activeTab === "acervo" && (
          <AdminArchiveTab onDataChange={loadOverview} />
        )}
        {activeTab === "mensagens" && (
          <AdminContactsTab onDataChange={loadOverview} />
        )}
      </div>
    </section>
  );
}
