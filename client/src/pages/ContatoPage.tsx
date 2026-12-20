import { useState, type FormEvent } from "react";

export function ContatoPage() {
  const [nome, setNome] = useState("");
  const [email, setEmail] = useState("");
  const [mensagem, setMensagem] = useState("");
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  function handleSubmit(event: FormEvent) {
    event.preventDefault();
    if (!nome.trim() || !email.trim() || !mensagem.trim()) {
      setIsError(true);
      setFeedback("Preencha todos os campos antes de enviar.");
      return;
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
      setIsError(true);
      setFeedback("Informe um endereço de e-mail válido.");
      return;
    }

    setIsError(false);
    setFeedback(
      `Obrigado, ${nome.trim()}! Mensagem registrada localmente (conecte um serviço de e-mail no backend quando desejar receber respostas).`
    );
    setNome("");
    setEmail("");
    setMensagem("");
  }

  return (
    <section className="view active" aria-labelledby="contato-title">
      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Fale Conosco —</span>
          <h1 id="contato-title">
            <span className="text-gold">Contato</span>
          </h1>
        </div>
      </div>

      <div className="glass-panel narrow-panel">
        <p className="panel-lead">
          Tem sugestões de novas olimpíadas, encontrou algum link fora do ar ou quer contribuir com questões autorais? Envie uma mensagem abaixo.
        </p>
        <form className="contact-form" onSubmit={handleSubmit} noValidate>
          <div className="form-field">
            <label htmlFor="nome">Seu nome</label>
            <input
              id="nome"
              type="text"
              value={nome}
              onChange={(e) => setNome(e.target.value)}
              placeholder="Ex: Ana Silva"
              required
            />
          </div>
          <div className="form-field">
            <label htmlFor="email">Seu e-mail</label>
            <input
              id="email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="ana@exemplo.com"
              required
            />
          </div>
          <div className="form-field">
            <label htmlFor="mensagem">Mensagem</label>
            <textarea
              id="mensagem"
              rows={4}
              value={mensagem}
              onChange={(e) => setMensagem(e.target.value)}
              placeholder="Escreva sua dúvida, sugestão ou feedback..."
              required
            />
          </div>
          <button type="submit" className="btn-cta-lg form-submit">
            Enviar mensagem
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
