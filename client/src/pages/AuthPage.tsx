import { useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export function AuthPage() {
  const [mode, setMode] = useState<"login" | "register">("login");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);

  const { login, register, user, logout } = useAuth();
  const navigate = useNavigate();

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setSubmitting(true);
    setMessage("");
    setIsError(false);

    try {
      if (mode === "login") {
        await login(email.trim(), password);
      } else {
        await register(name.trim(), email.trim(), password);
      }
      navigate("/");
    } catch (err) {
      setIsError(true);
      setMessage(
        err instanceof Error ? err.message : "Erro ao autenticar. Tente novamente."
      );
    } finally {
      setSubmitting(false);
    }
  }

  if (user) {
    return (
      <section className="view active" aria-labelledby="account-title">
        <div className="olympiad-hero centered-hero">
          <div>
            <span className="eyebrow">— Sua Conta —</span>
            <h1 id="account-title">
              Olá, <span className="text-gold">{user.name}</span>
            </h1>
          </div>
        </div>
        <div className="glass-panel narrow-panel text-center">
          <p className="panel-lead">
            Você está conectado com <strong>{user.email}</strong> (perfil:{" "}
            <strong>{user.role === "admin" ? "Equipe / Autor" : "Estudante"}</strong>).
          </p>
          <p className="cta-note" style={{ margin: "12px auto 20px" }}>
            Seu progresso nos checklists de preparação é salvo automaticamente no MongoDB.
          </p>
          <button type="button" className="btn-gold wide" onClick={logout}>
            Sair da conta
          </button>
        </div>
      </section>
    );
  }

  return (
    <section className="view active" aria-labelledby="auth-title">
      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Área do Estudante —</span>
          <h1 id="auth-title">
            {mode === "login" ? (
              <>
                Entrar no <span className="text-gold">PreparOlímpia</span>
              </>
            ) : (
              <>
                Criar <span className="text-gold">Conta Gratuita</span>
              </>
            )}
          </h1>
        </div>
      </div>

      <div className="glass-panel narrow-panel">
        <div className="auth-tabs" role="tablist">
          <button
            type="button"
            role="tab"
            aria-selected={mode === "login"}
            className={mode === "login" ? "auth-tab active" : "auth-tab"}
            onClick={() => {
              setMode("login");
              setMessage("");
            }}
          >
            Entrar
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={mode === "register"}
            className={mode === "register" ? "auth-tab active" : "auth-tab"}
            onClick={() => {
              setMode("register");
              setMessage("");
            }}
          >
            Criar conta
          </button>
        </div>

        <form className="contact-form" onSubmit={handleSubmit}>
          {mode === "register" && (
            <div className="form-field">
              <label htmlFor="auth-name">Nome completo</label>
              <input
                id="auth-name"
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Ex: Lucas Pereira"
                required
              />
            </div>
          )}

          <div className="form-field">
            <label htmlFor="auth-email">E-mail</label>
            <input
              id="auth-email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="estudante@exemplo.com"
              required
            />
          </div>

          <div className="form-field">
            <label htmlFor="auth-password">Senha</label>
            <input
              id="auth-password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder={mode === "register" ? "Mínimo 6 caracteres" : "Sua senha"}
              minLength={mode === "register" ? 6 : 1}
              required
            />
          </div>

          <button type="submit" className="btn-cta-lg form-submit" disabled={submitting}>
            {submitting
              ? "Aguarde..."
              : mode === "login"
                ? "Entrar"
                : "Criar conta gratuita"}
          </button>

          {message && (
            <p
              className="form-feedback"
              style={{ color: isError ? "#ffdf7e" : "#9ef0b8" }}
              role="status"
            >
              {message}
            </p>
          )}
        </form>

        <p className="cta-note text-center" style={{ marginTop: 14 }}>
          Autenticação integrada ao backend Express + JWT + MongoDB (configure <code>MONGODB_URI</code> e <code>JWT_SECRET</code> em <code>server/.env</code>).
        </p>
      </div>
    </section>
  );
}
