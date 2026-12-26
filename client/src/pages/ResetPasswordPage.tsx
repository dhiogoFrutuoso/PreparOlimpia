import { useState, type FormEvent } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { api } from "../lib/api";

const PASSWORD_POLICY_HINT =
  "Use pelo menos 8 caracteres com letra maiúscula, minúscula e número.";

export function ResetPasswordPage() {
  const [searchParams] = useSearchParams();
  const token = (searchParams.get("token") || "").trim();

  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [done, setDone] = useState(false);
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setFeedback("");
    setIsError(false);

    if (
      password.length < 8 ||
      !/[a-z]/.test(password) ||
      !/[A-Z]/.test(password) ||
      !/[0-9]/.test(password)
    ) {
      setIsError(true);
      setFeedback(PASSWORD_POLICY_HINT);
      return;
    }

    if (password !== confirmPassword) {
      setIsError(true);
      setFeedback("As senhas não coincidem.");
      return;
    }

    setSubmitting(true);
    try {
      const res = await api.resetPassword({ token, password });
      setDone(true);
      setFeedback(res.message);
      setPassword("");
      setConfirmPassword("");
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error
          ? err.message
          : "Não foi possível redefinir a senha. Solicite um novo link."
      );
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="view active" aria-labelledby="reset-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Entrar", to: "/entrar" },
          { label: "Redefinir senha" },
        ]}
      />

      <header className="page-intro">
        <h1 id="reset-title">Redefinir senha</h1>
        <p>
          Escolha uma nova senha forte. Ao concluir, todas as sessões anteriores da sua
          conta serão encerradas por segurança.
        </p>
      </header>

      <div className="paper-band auth-recovery-band">
        {!token ? (
          <div className="profile-form">
            <p className="profile-feedback is-error" role="alert">
              Link incompleto ou inválido. Solicite um novo link de redefinição para
              continuar.
            </p>
            <div className="profile-form-actions">
              <Link to="/esqueci-senha" className="btn-gold">
                Solicitar novo link
              </Link>
              <Link to="/entrar" className="paper-inline-link">
                Voltar para entrar
              </Link>
            </div>
          </div>
        ) : done ? (
          <div className="profile-form">
            <p className="profile-feedback is-ok" role="status">
              {feedback}
            </p>
            <div className="profile-form-actions">
              <Link to="/entrar" className="btn-gold">
                Entrar com a nova senha
              </Link>
            </div>
          </div>
        ) : (
          <form className="profile-form" onSubmit={handleSubmit}>
            <div className="profile-field">
              <label htmlFor="reset-password">Nova senha</label>
              <input
                id="reset-password"
                type="password"
                autoComplete="new-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                minLength={8}
                maxLength={128}
                required
              />
              <span className="profile-field-hint">{PASSWORD_POLICY_HINT}</span>
            </div>

            <div className="profile-field">
              <label htmlFor="reset-confirm">Confirmar nova senha</label>
              <input
                id="reset-confirm"
                type="password"
                autoComplete="new-password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                minLength={8}
                maxLength={128}
                required
              />
            </div>

            <div className="profile-form-actions">
              <button type="submit" className="btn-gold" disabled={submitting}>
                {submitting ? "Salvando..." : "Salvar nova senha"}
              </button>
              <Link to="/esqueci-senha" className="paper-inline-link">
                Solicitar outro link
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
        )}
      </div>
    </section>
  );
}
