import { useEffect, useRef, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { useAuth } from "../context/AuthContext";
import { api } from "../lib/api";

export function VerifyEmailPage() {
  const [searchParams] = useSearchParams();
  const token = (searchParams.get("token") || "").trim();
  const { user, refreshUser } = useAuth();
  const executedRef = useRef(false);

  const [status, setStatus] = useState<"idle" | "loading" | "ok" | "error">(
    token ? "loading" : "error"
  );
  const [message, setMessage] = useState(
    token
      ? "Confirmando seu endereço de e-mail..."
      : "Link de verificação inválido ou incompleto."
  );

  useEffect(() => {
    if (!token || executedRef.current) return;
    executedRef.current = true;

    api
      .verifyEmail({ token })
      .then((res) => {
        setStatus("ok");
        setMessage(res.message);
        if (user) {
          void refreshUser().catch(() => undefined);
        }
      })
      .catch((err) => {
        setStatus("error");
        setMessage(
          err instanceof Error
            ? err.message
            : "Não foi possível verificar este link."
        );
      });
  }, [token, user, refreshUser]);

  return (
    <section className="view active" aria-labelledby="verify-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Verificação de e-mail" },
        ]}
      />

      <header className="page-intro">
        <h1 id="verify-title">Verificação de e-mail</h1>
        <p>Confirmação de endereço para aumentar a segurança da sua conta.</p>
      </header>

      <div className="paper-band auth-recovery-band">
        <p
          className={`profile-feedback ${
            status === "ok" ? "is-ok" : status === "error" ? "is-error" : ""
          }`}
          role="status"
        >
          {message}
        </p>

        <div className="profile-form-actions" style={{ marginTop: 18 }}>
          <Link to={user ? "/perfil" : "/entrar"} className="btn-gold">
            {user ? "Ir para Meu perfil" : "Entrar na conta"}
          </Link>
          <Link to="/atividades" className="paper-inline-link">
            Explorar atividades
          </Link>
        </div>
      </div>
    </section>
  );
}
