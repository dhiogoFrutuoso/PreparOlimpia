import { useState, type FormEvent } from "react";
import { Link } from "react-router-dom";
import {
  isTurnstileEnabled,
  TurnstileWidget,
} from "../components/common/TurnstileWidget";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { api } from "../lib/api";

export function ForgotPasswordPage() {
  const [email, setEmail] = useState("");
  const [turnstileToken, setTurnstileToken] = useState("");
  const [turnstileReset, setTurnstileReset] = useState(0);
  const [submitting, setSubmitting] = useState(false);
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setFeedback("");
    setIsError(false);

    if (isTurnstileEnabled && !turnstileToken) {
      setIsError(true);
      setFeedback("Conclua a verificação anti-robô antes de continuar.");
      return;
    }

    setSubmitting(true);
    try {
      const res = await api.forgotPassword({
        email: email.trim(),
        turnstileToken: turnstileToken || undefined,
      });
      setFeedback(res.message);
      setEmail("");
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error
          ? err.message
          : "Não foi possível enviar o pedido agora. Tente novamente."
      );
      setTurnstileToken("");
      setTurnstileReset((prev) => prev + 1);
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="view active" aria-labelledby="forgot-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Entrar", to: "/entrar" },
          { label: "Recuperar senha" },
        ]}
      />

      <header className="page-intro">
        <h1 id="forgot-title">Recuperar senha</h1>
        <p>
          Informe o e-mail da sua conta. Se ele estiver cadastrado, enviaremos um link de
          uso único com validade curta para criar uma nova senha.
        </p>
      </header>

      <div className="paper-band auth-recovery-band">
        <form className="profile-form" onSubmit={handleSubmit}>
          <div className="profile-field">
            <label htmlFor="forgot-email">E-mail da conta</label>
            <input
              id="forgot-email"
              type="email"
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="estudante@exemplo.com"
              maxLength={160}
              required
            />
          </div>

          <TurnstileWidget
            onVerify={(token) => setTurnstileToken(token)}
            onExpire={() => setTurnstileToken("")}
            resetSignal={turnstileReset}
          />

          <div className="profile-form-actions">
            <button type="submit" className="btn-gold" disabled={submitting}>
              {submitting ? "Enviando..." : "Enviar link de redefinição"}
            </button>
            <Link to="/entrar" className="paper-inline-link">
              Voltar para entrar
            </Link>
          </div>

          {feedback && (
            <p
              className={`profile-feedback ${isError ? "is-error" : "is-ok"}`}
              role="status"
            >
              {feedback}
            </p>
          )}
        </form>
      </div>
    </section>
  );
}
