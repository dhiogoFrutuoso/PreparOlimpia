import { useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  isTurnstileEnabled,
  TurnstileWidget,
} from "../components/common/TurnstileWidget";
import { useAuth } from "../context/AuthContext";

const PASSWORD_POLICY_HINT =
  "Use pelo menos 8 caracteres com letra maiúscula, minúscula e número.";

export function AuthPage() {
  const [mode, setMode] = useState<"login" | "register">("login");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [turnstileToken, setTurnstileToken] = useState("");
  const [turnstileReset, setTurnstileReset] = useState(0);
  const [submitting, setSubmitting] = useState(false);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);

  const { login, register, user, logout } = useAuth();
  const navigate = useNavigate();

  function switchMode(nextMode: "login" | "register") {
    setMode(nextMode);
    setMessage("");
    setIsError(false);
    setTurnstileToken("");
    setTurnstileReset((prev) => prev + 1);
  }

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setMessage("");
    setIsError(false);

    if (mode === "register") {
      if (
        password.length < 8 ||
        !/[a-z]/.test(password) ||
        !/[A-Z]/.test(password) ||
        !/[0-9]/.test(password)
      ) {
        setIsError(true);
        setMessage(PASSWORD_POLICY_HINT);
        return;
      }
    }

    if (isTurnstileEnabled && !turnstileToken) {
      setIsError(true);
      setMessage("Conclua a verificação anti-robô antes de continuar.");
      return;
    }

    setSubmitting(true);

    try {
      if (mode === "login") {
        await login(email.trim(), password, turnstileToken || undefined);
      } else {
        await register(
          name.trim(),
          email.trim(),
          password,
          turnstileToken || undefined
        );
      }
      navigate("/");
    } catch (err) {
      setIsError(true);
      setMessage(
        err instanceof Error ? err.message : "Erro ao autenticar. Tente novamente."
      );
      setTurnstileToken("");
      setTurnstileReset((prev) => prev + 1);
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
            <strong>{user.role === "admin" ? "Administrador" : "Estudante"}</strong>).
          </p>
          <p className="cta-note" style={{ margin: "12px auto 20px" }}>
            Seu progresso nos checklists de preparação é salvo automaticamente na sua conta.
          </p>
          <button
            type="button"
            className="btn-gold wide"
            onClick={() => {
              void logout();
            }}
          >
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
            onClick={() => switchMode("login")}
          >
            Entrar
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={mode === "register"}
            className={mode === "register" ? "auth-tab active" : "auth-tab"}
            onClick={() => switchMode("register")}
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
                autoComplete="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Ex: Lucas Pereira"
                minLength={2}
                maxLength={100}
                required
              />
            </div>
          )}

          <div className="form-field">
            <label htmlFor="auth-email">E-mail</label>
            <input
              id="auth-email"
              type="email"
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="estudante@exemplo.com"
              maxLength={160}
              required
            />
          </div>

          <div className="form-field">
            <label htmlFor="auth-password">Senha</label>
            <input
              id="auth-password"
              type="password"
              autoComplete={mode === "register" ? "new-password" : "current-password"}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder={mode === "register" ? "Mínimo 8 caracteres" : "Sua senha"}
              minLength={mode === "register" ? 8 : 1}
              maxLength={128}
              required
            />
            {mode === "register" && (
              <span className="form-hint">{PASSWORD_POLICY_HINT}</span>
            )}
          </div>

          <TurnstileWidget
            onVerify={(token) => setTurnstileToken(token)}
            onExpire={() => setTurnstileToken("")}
            resetSignal={turnstileReset}
          />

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
          Sua sessão usa cookie seguro <code>HttpOnly</code>. Ao continuar, você
          concorda com nossos{" "}
          <Link to="/termos" className="legal-inline-link">
            Termos de Uso
          </Link>{" "}
          e{" "}
          <Link to="/privacidade" className="legal-inline-link">
            Política de Privacidade
          </Link>
          .
        </p>
      </div>
    </section>
  );
}
