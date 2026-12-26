import { useEffect, useRef, useState, type FormEvent } from "react";
import { Link, useSearchParams } from "react-router-dom";
import {
  isTurnstileEnabled,
  TurnstileWidget,
} from "../components/common/TurnstileWidget";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { api } from "../lib/api";
import type { ContactSubject } from "../types";

const SUBJECT_OPTIONS: Array<{ value: ContactSubject; label: string }> = [
  { value: "duvida", label: "Dúvida sobre a plataforma" },
  { value: "sugestao", label: "Sugestão de conteúdo ou olimpíada" },
  { value: "erro-questao", label: "Erro em questão (gabarito, fórmula ou figura)" },
  { value: "link-quebrado", label: "Link oficial fora do ar" },
  { value: "takedown", label: "Solicitação de remoção (direitos autorais / takedown)" },
  { value: "privacidade-lgpd", label: "Privacidade / LGPD (acesso ou exclusão)" },
  { value: "outro", label: "Outro assunto" },
];

const VALID_SUBJECTS = new Set<ContactSubject>(
  SUBJECT_OPTIONS.map((item) => item.value)
);

export function ContatoPage() {
  const [searchParams] = useSearchParams();
  const prefilledRef = useRef(false);

  const [nome, setNome] = useState("");
  const [email, setEmail] = useState("");
  const [subject, setSubject] = useState<ContactSubject>("duvida");
  const [mensagem, setMensagem] = useState("");
  const [consentLgpd, setConsentLgpd] = useState(false);
  const [website, setWebsite] = useState(""); // honeypot anti-spam
  const [turnstileToken, setTurnstileToken] = useState("");
  const [turnstileReset, setTurnstileReset] = useState(0);
  const [submitting, setSubmitting] = useState(false);
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  useEffect(() => {
    if (prefilledRef.current) return;
    const rawSubject = (searchParams.get("subject") || "").trim() as ContactSubject;
    const rawContext = (searchParams.get("context") || "").trim().slice(0, 400);

    if (VALID_SUBJECTS.has(rawSubject)) {
      setSubject(rawSubject);
    }
    if (rawContext) {
      setMensagem(`Referência: ${rawContext}\n\nDescreva o que encontrou: `);
    }
    if (rawSubject || rawContext) {
      prefilledRef.current = true;
    }
  }, [searchParams]);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setFeedback("");
    setIsError(false);

    if (nome.trim().length < 2) {
      setIsError(true);
      setFeedback("Informe seu nome (mínimo 2 caracteres).");
      return;
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
      setIsError(true);
      setFeedback("Informe um endereço de e-mail válido.");
      return;
    }
    if (mensagem.trim().length < 10) {
      setIsError(true);
      setFeedback("Escreva uma mensagem com pelo menos 10 caracteres.");
      return;
    }
    if (!consentLgpd) {
      setIsError(true);
      setFeedback("Confirme o aceite da Política de Privacidade antes de enviar.");
      return;
    }
    if (isTurnstileEnabled && !turnstileToken) {
      setIsError(true);
      setFeedback("Conclua a verificação anti-robô antes de enviar.");
      return;
    }

    setSubmitting(true);
    try {
      const response = await api.submitContact({
        name: nome.trim(),
        email: email.trim(),
        subject,
        message: mensagem.trim(),
        consentLgpd,
        website,
        turnstileToken: turnstileToken || undefined,
      });

      setIsError(false);
      setFeedback(response.message);
      setNome("");
      setEmail("");
      setSubject("duvida");
      setMensagem("");
      setConsentLgpd(false);
      setWebsite("");
      setTurnstileToken("");
      setTurnstileReset((prev) => prev + 1);
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error
          ? err.message
          : "Não foi possível enviar sua mensagem. Tente novamente."
      );
      setTurnstileToken("");
      setTurnstileReset((prev) => prev + 1);
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="view active" aria-labelledby="contato-title">
      <Breadcrumb items={[{ label: "Início", to: "/" }, { label: "Contato" }]} />

      <header className="page-intro">
        <h1 id="contato-title">Contato</h1>
        <p>
          Envie sugestões de olimpíadas, reporte links fora do ar ou faça solicitações
          relacionadas à privacidade e dados pessoais (LGPD).
        </p>
      </header>

      <div className="glass-panel narrow-panel">
        <form className="contact-form" onSubmit={handleSubmit} noValidate>
          {/* Campo honeypot oculto para bloquear envio automatizado (bots) */}
          <div className="form-honeypot" aria-hidden="true">
            <label htmlFor="contato-website">Não preencha este campo</label>
            <input
              id="contato-website"
              type="text"
              tabIndex={-1}
              autoComplete="off"
              value={website}
              onChange={(e) => setWebsite(e.target.value)}
            />
          </div>

          <div className="form-field">
            <label htmlFor="nome">Seu nome</label>
            <input
              id="nome"
              type="text"
              autoComplete="name"
              value={nome}
              onChange={(e) => setNome(e.target.value)}
              placeholder="Ex: Ana Silva"
              minLength={2}
              maxLength={100}
              required
            />
          </div>

          <div className="form-field">
            <label htmlFor="email">Seu e-mail</label>
            <input
              id="email"
              type="email"
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="ana@exemplo.com"
              maxLength={160}
              required
            />
          </div>

          <div className="form-field">
            <label htmlFor="assunto">Assunto</label>
            <select
              id="assunto"
              value={subject}
              onChange={(e) => setSubject(e.target.value as ContactSubject)}
            >
              {SUBJECT_OPTIONS.map((opt) => (
                <option key={opt.value} value={opt.value}>
                  {opt.label}
                </option>
              ))}
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="mensagem">Mensagem</label>
            <textarea
              id="mensagem"
              rows={4}
              value={mensagem}
              onChange={(e) => setMensagem(e.target.value)}
              placeholder="Escreva sua dúvida, sugestão ou solicitação..."
              minLength={10}
              maxLength={2000}
              required
            />
          </div>

          <label className="form-checkbox-row" htmlFor="consent-lgpd">
            <input
              id="consent-lgpd"
              type="checkbox"
              checked={consentLgpd}
              onChange={(e) => setConsentLgpd(e.target.checked)}
              required
            />
            <span>
              Li e concordo com a{" "}
              <Link to="/privacidade" className="legal-inline-link">
                Política de Privacidade
              </Link>{" "}
              para o envio e tratamento desta mensagem.
            </span>
          </label>

          <TurnstileWidget
            onVerify={(token) => setTurnstileToken(token)}
            onExpire={() => setTurnstileToken("")}
            resetSignal={turnstileReset}
          />

          <button
            type="submit"
            className="btn-cta-lg form-submit"
            disabled={submitting}
          >
            {submitting ? "Enviando..." : "Enviar mensagem"}
          </button>

          {feedback && (
            <p
              className="form-feedback"
              style={{ color: isError ? "#ffdf7e" : "#9ef0b8" }}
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
