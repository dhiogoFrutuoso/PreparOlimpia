import { useEffect, useState, type FormEvent } from "react";
import {
  LuArrowRight,
  LuCheck,
  LuDownload,
  LuLogOut,
  LuMail,
  LuShieldAlert,
  LuTrash2,
  LuUser,
} from "react-icons/lu";
import { Link, useNavigate } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { useAuth } from "../context/AuthContext";
import { api } from "../lib/api";

function formatDatePt(iso?: string): string | null {
  if (!iso) return null;
  const parsed = Date.parse(iso);
  if (Number.isNaN(parsed)) return null;
  return new Intl.DateTimeFormat("pt-BR", {
    day: "2-digit",
    month: "long",
    year: "numeric",
  }).format(new Date(parsed));
}

export function PerfilPage() {
  const {
    user,
    loading,
    checkedKeys,
    questionProgress,
    logout,
    updateProfile,
    deleteAccount,
  } = useAuth();
  const navigate = useNavigate();

  const [name, setName] = useState("");
  const [nickname, setNickname] = useState("");
  const [savingProfile, setSavingProfile] = useState(false);
  const [profileMessage, setProfileMessage] = useState("");
  const [profileError, setProfileError] = useState(false);

  const [exporting, setExporting] = useState(false);
  const [exportMessage, setExportMessage] = useState("");
  const [exportError, setExportError] = useState(false);

  const [resendingVerify, setResendingVerify] = useState(false);
  const [verifyMessage, setVerifyMessage] = useState("");
  const [verifyError, setVerifyError] = useState(false);

  const [deleteOpen, setDeleteOpen] = useState(false);
  const [deletePassword, setDeletePassword] = useState("");
  const [deleteConfirmText, setDeleteConfirmText] = useState("");
  const [deleting, setDeleting] = useState(false);
  const [deleteError, setDeleteError] = useState("");

  useEffect(() => {
    if (user) {
      setName(user.name || "");
      setNickname(user.nickname || "");
    }
  }, [user]);

  const totalAnswered = questionProgress.length;
  const correctCount = questionProgress.filter((item) => item.correct).length;
  const accuracyPercent =
    totalAnswered > 0 ? Math.round((correctCount / totalAnswered) * 100) : 0;
  const checklistCount = checkedKeys.length;
  const memberSince = formatDatePt(user?.createdAt);

  async function handleSaveProfile(event: FormEvent) {
    event.preventDefault();
    setProfileMessage("");
    setProfileError(false);

    const trimmedName = name.trim();
    const trimmedNickname = nickname.trim();

    if (trimmedName.length < 2) {
      setProfileError(true);
      setProfileMessage("Informe um nome com pelo menos 2 caracteres.");
      return;
    }

    if (trimmedNickname.length === 1) {
      setProfileError(true);
      setProfileMessage("O apelido deve ter pelo menos 2 caracteres ou ficar vazio.");
      return;
    }

    setSavingProfile(true);
    try {
      await updateProfile({
        name: trimmedName,
        nickname: trimmedNickname,
      });
      setProfileMessage("Dados atualizados com sucesso.");
    } catch (err) {
      setProfileError(true);
      setProfileMessage(
        err instanceof Error ? err.message : "Não foi possível salvar as alterações."
      );
    } finally {
      setSavingProfile(false);
    }
  }

  async function handleExport() {
    setExportMessage("");
    setExportError(false);
    setExporting(true);

    try {
      const { blob, filename } = await api.exportMyData();
      const url = URL.createObjectURL(blob);
      const anchor = document.createElement("a");
      anchor.href = url;
      anchor.download = filename;
      document.body.appendChild(anchor);
      anchor.click();
      anchor.remove();
      URL.revokeObjectURL(url);
      setExportMessage(`Arquivo "${filename}" preparado para download.`);
    } catch (err) {
      setExportError(true);
      setExportMessage(
        err instanceof Error ? err.message : "Não foi possível exportar seus dados."
      );
    } finally {
      setExporting(false);
    }
  }

  async function handleResendVerification() {
    setVerifyMessage("");
    setVerifyError(false);
    setResendingVerify(true);

    try {
      const res = await api.resendVerification();
      setVerifyMessage(res.message);
    } catch (err) {
      setVerifyError(true);
      setVerifyMessage(
        err instanceof Error ? err.message : "Não foi possível solicitar a verificação."
      );
    } finally {
      setResendingVerify(false);
    }
  }

  async function handleLogoutAll() {
    await logout();
    navigate("/");
  }

  async function handleDeleteAccount(event: FormEvent) {
    event.preventDefault();
    setDeleteError("");

    if (deleteConfirmText.trim() !== "EXCLUIR") {
      setDeleteError('Digite "EXCLUIR" em letras maiúsculas para confirmar.');
      return;
    }

    if (!deletePassword) {
      setDeleteError("Informe sua senha atual para confirmar a exclusão.");
      return;
    }

    setDeleting(true);
    try {
      await deleteAccount(deletePassword, "EXCLUIR");
      navigate("/", { replace: true });
    } catch (err) {
      setDeleteError(
        err instanceof Error ? err.message : "Não foi possível excluir a conta."
      );
    } finally {
      setDeleting(false);
    }
  }

  if (loading) {
    return (
      <section className="view active" aria-labelledby="perfil-title">
        <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Meu perfil" }]} />
        <header className="page-intro">
          <h1 id="perfil-title">Meu perfil</h1>
          <p>Carregando informações da sua conta...</p>
        </header>
      </section>
    );
  }

  if (!user) {
    return (
      <section className="view active" aria-labelledby="perfil-title">
        <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Meu perfil" }]} />

        <header className="page-intro">
          <h1 id="perfil-title">Meu perfil</h1>
          <p>
            Você pode estudar normalmente sem criar conta. O progresso feito neste
            navegador continua salvo localmente mesmo sem login.
          </p>
        </header>

        <div className="paper-band profile-guest-band">
          <div className="profile-guest-copy">
            <h2>O que muda quando você entra</h2>
            <p>
              Com uma conta gratuita, seus checklists e o histórico de questões
              resolvidas ficam sincronizados entre celular e computador, e você
              controla seus próprios dados diretamente por aqui.
            </p>
          </div>

          <div className="profile-stats-strip" aria-label="Resumo local neste navegador">
            <div className="profile-stat">
              <span className="profile-stat-value">{totalAnswered}</span>
              <span className="profile-stat-label">Questões resolvidas (local)</span>
            </div>
            <div className="profile-stat">
              <span className="profile-stat-value">{correctCount}</span>
              <span className="profile-stat-label">Acertos registrados</span>
            </div>
            <div className="profile-stat">
              <span className="profile-stat-value">{accuracyPercent}%</span>
              <span className="profile-stat-label">Aproveitamento</span>
            </div>
            <div className="profile-stat">
              <span className="profile-stat-value">{checklistCount}</span>
              <span className="profile-stat-label">Itens de checklist</span>
            </div>
          </div>

          <div className="profile-guest-actions">
            <Link to="/entrar" className="btn-gold">
              <LuUser className="inline-icon" aria-hidden="true" />
              <span>Entrar ou criar conta</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
            <Link to="/atividades/matematica/mistos" className="paper-inline-link">
              Continuar estudando sem login
            </Link>
          </div>
        </div>

        <div className="editorial-section">
          <h2 className="editorial-heading">Controles de privacidade disponíveis na conta</h2>
          <ol className="editorial-list">
            <li>
              <span className="editorial-index">01</span>
              <div>
                <h3>Nome e apelido público opcional</h3>
                <p>
                  Defina como quer aparecer em recursos futuros de comunidade, evitando
                  expor nome completo ou e-mail de estudantes menores de idade.
                </p>
              </div>
            </li>
            <li>
              <span className="editorial-index">02</span>
              <div>
                <h3>Exportação dos seus dados em JSON</h3>
                <p>
                  Baixe a qualquer momento uma cópia legível da sua conta, do checklist e
                  das questões respondidas, sem senhas ou segredos internos.
                </p>
              </div>
            </li>
            <li>
              <span className="editorial-index">03</span>
              <div>
                <h3>Encerramento de sessões e exclusão permanente</h3>
                <p>
                  Saia revogando todas as sessões ativas ou exclua definitivamente sua
                  conta com confirmação de senha atual (LGPD, art. 18).
                </p>
              </div>
            </li>
          </ol>
        </div>
      </section>
    );
  }

  const displayTitle = user.nickname?.trim() || user.name.split(" ")[0];

  return (
    <section className="view active" aria-labelledby="perfil-title">
      <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Meu perfil" }]} />

      <header className="page-intro profile-header-intro">
        <div>
          <h1 id="perfil-title">Olá, {displayTitle}</h1>
          <p>
            Conectado como <strong>{user.email}</strong>
            {memberSince ? ` · Conta criada em ${memberSince}` : ""}
            {user.role === "admin" ? " · Administrador" : " · Estudante"}
          </p>
        </div>
        <button
          type="button"
          className="btn-outline-light profile-logout-top"
          onClick={() => {
            void handleLogoutAll();
          }}
        >
          <LuLogOut className="inline-icon" aria-hidden="true" />
          <span>Sair e encerrar sessões</span>
        </button>
      </header>

      {/* Progresso de estudo */}
      <div className="paper-band profile-progress-band">
        <div className="profile-band-head">
          <h2>Resumo de progresso</h2>
          <Link to="/atividades/matematica/mistos" className="paper-inline-link">
            Ir para o banco de questões
          </Link>
        </div>

        <div className="profile-stats-strip" aria-label="Indicadores de progresso">
          <div className="profile-stat">
            <span className="profile-stat-value">{totalAnswered}</span>
            <span className="profile-stat-label">Questões resolvidas</span>
          </div>
          <div className="profile-stat">
            <span className="profile-stat-value">{correctCount}</span>
            <span className="profile-stat-label">Acertos</span>
          </div>
          <div className="profile-stat">
            <span className="profile-stat-value">{accuracyPercent}%</span>
            <span className="profile-stat-label">Aproveitamento</span>
          </div>
          <div className="profile-stat">
            <span className="profile-stat-value">{checklistCount}</span>
            <span className="profile-stat-label">Checklist concluído</span>
          </div>
        </div>

        <div className="profile-verify-row">
          <div className="profile-verify-status">
            {user.emailVerified ? (
              <>
                <LuCheck className="inline-icon profile-ok-icon" aria-hidden="true" />
                <span>E-mail verificado.</span>
              </>
            ) : (
              <>
                <LuMail className="inline-icon" aria-hidden="true" />
                <span>
                  E-mail ainda não verificado. Seu acesso aos estudos continua liberado
                  normalmente.
                </span>
              </>
            )}
          </div>
          {!user.emailVerified && (
            <button
              type="button"
              className="paper-action-link"
              disabled={resendingVerify}
              onClick={() => {
                void handleResendVerification();
              }}
            >
              {resendingVerify ? "Enviando..." : "Reenviar confirmação"}
            </button>
          )}
        </div>
        {verifyMessage && (
          <p
            className={`profile-feedback ${verifyError ? "is-error" : "is-ok"}`}
            role="status"
          >
            {verifyMessage}
          </p>
        )}

        {user.role === "admin" && (
          <div className="profile-admin-note">
            <LuShieldAlert className="inline-icon" aria-hidden="true" />
            <div>
              <strong>Conta administrativa:</strong> mantenha uma senha longa e exclusiva.
              A autenticação em duas etapas (MFA/TOTP) permanece no planejamento de
              hardening.{" "}
              <Link to="/admin" className="legal-inline-link profile-admin-link">
                Abrir painel administrativo
              </Link>
            </div>
          </div>
        )}
      </div>

      {/* Edição de dados básicos */}
      <section className="profile-section" aria-labelledby="profile-data-heading">
        <div className="profile-section-copy">
          <h2 id="profile-data-heading">Dados da conta</h2>
          <p>
            O apelido público é opcional e serve para proteger sua identidade (especialmente
            de estudantes menores de idade) quando rankings e salas de estudo forem
            ativados.
          </p>
        </div>

        <form className="profile-form" onSubmit={handleSaveProfile}>
          <div className="profile-field">
            <label htmlFor="profile-name">Nome</label>
            <input
              id="profile-name"
              type="text"
              autoComplete="name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              minLength={2}
              maxLength={100}
              required
            />
          </div>

          <div className="profile-field">
            <label htmlFor="profile-nickname">Apelido público (opcional)</label>
            <input
              id="profile-nickname"
              type="text"
              value={nickname}
              onChange={(e) => setNickname(e.target.value)}
              placeholder="Ex: euler_ce, Lu2026"
              maxLength={40}
            />
            <span className="profile-field-hint">
              Deixe em branco se não quiser usar apelido. Não coloque telefone, endereço ou
              sobrenome completo.
            </span>
          </div>

          <div className="profile-form-actions">
            <button type="submit" className="btn-gold" disabled={savingProfile}>
              {savingProfile ? "Salvando..." : "Salvar alterações"}
            </button>
            {profileMessage && (
              <span
                className={`profile-inline-feedback ${profileError ? "is-error" : "is-ok"}`}
                role="status"
              >
                {profileMessage}
              </span>
            )}
          </div>
        </form>
      </section>

      {/* Exportação LGPD */}
      <section className="profile-section" aria-labelledby="profile-export-heading">
        <div className="profile-section-copy">
          <h2 id="profile-export-heading">Exportar meus dados (LGPD)</h2>
          <p>
            Baixe um arquivo <code>.json</code> com suas informações básicas da conta,
            itens de checklist e histórico de questões respondidas. Nenhuma senha ou dado
            interno de segurança é incluído.
          </p>
        </div>

        <div className="profile-export-actions">
          <button
            type="button"
            className="btn-outline-light"
            disabled={exporting}
            onClick={() => {
              void handleExport();
            }}
          >
            <LuDownload className="inline-icon" aria-hidden="true" />
            <span>{exporting ? "Gerando arquivo..." : "Baixar meus dados (JSON)"}</span>
          </button>
          {exportMessage && (
            <span
              className={`profile-inline-feedback ${exportError ? "is-error" : "is-ok"}`}
              role="status"
            >
              {exportMessage}
            </span>
          )}
        </div>
      </section>

      {/* Exclusão permanente */}
      <section
        className="profile-section profile-danger-section"
        aria-labelledby="profile-delete-heading"
      >
        <div className="profile-section-copy">
          <h2 id="profile-delete-heading">Excluir conta e dados</h2>
          <p>
            Esta ação apaga permanentemente sua conta, checklist sincronizado e histórico
            de questões dos nossos servidores. Não há como desfazer.
          </p>
        </div>

        {!deleteOpen ? (
          <div>
            <button
              type="button"
              className="btn-danger-outline"
              onClick={() => {
                setDeleteOpen(true);
                setDeleteError("");
              }}
            >
              <LuTrash2 className="inline-icon" aria-hidden="true" />
              <span>Quero excluir minha conta</span>
            </button>
          </div>
        ) : (
          <form className="profile-form profile-delete-form" onSubmit={handleDeleteAccount}>
            <div className="profile-field">
              <label htmlFor="delete-confirm-text">
                Digite <strong>EXCLUIR</strong> para confirmar
              </label>
              <input
                id="delete-confirm-text"
                type="text"
                value={deleteConfirmText}
                onChange={(e) => setDeleteConfirmText(e.target.value)}
                placeholder="EXCLUIR"
                autoComplete="off"
                required
              />
            </div>

            <div className="profile-field">
              <label htmlFor="delete-password">Senha atual</label>
              <input
                id="delete-password"
                type="password"
                value={deletePassword}
                onChange={(e) => setDeletePassword(e.target.value)}
                autoComplete="current-password"
                placeholder="Digite sua senha atual"
                required
              />
            </div>

            {deleteError && (
              <p className="profile-inline-feedback is-error" role="alert">
                {deleteError}
              </p>
            )}

            <div className="profile-form-actions">
              <button type="submit" className="btn-danger-solid" disabled={deleting}>
                {deleting ? "Excluindo..." : "Confirmar exclusão permanente"}
              </button>
              <button
                type="button"
                className="btn-outline-light"
                disabled={deleting}
                onClick={() => {
                  setDeleteOpen(false);
                  setDeletePassword("");
                  setDeleteConfirmText("");
                  setDeleteError("");
                }}
              >
                Cancelar
              </button>
            </div>
          </form>
        )}
      </section>

      <p className="profile-legal-footnote">
        Consulte detalhes sobre cookies essenciais, retenção e proteção de menores na{" "}
        <Link to="/privacidade" className="legal-inline-link">
          Política de Privacidade
        </Link>
        .
      </p>
    </section>
  );
}
