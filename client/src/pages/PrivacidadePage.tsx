import { LuArrowRight, LuMail, LuShieldCheck } from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";

export function PrivacidadePage() {
  return (
    <section className="view active" aria-labelledby="privacidade-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Política de Privacidade" }]}
      />

      <header className="page-intro">
        <h1 id="privacidade-title">Política de Privacidade</h1>
        <p>
          Como o PreparOlímpia coleta, protege e trata dados de estudantes em
          conformidade com a Lei Geral de Proteção de Dados (Lei nº 13.709/2018 — LGPD).
        </p>
      </header>

      <article className="paper-band legal-document">
        <p className="legal-meta">
          Última atualização: dezembro de 2026 · Plataforma educacional 100% gratuita,
          sem anúncios e sem venda de dados.
        </p>

        <section className="legal-section">
          <h2>
            <span className="legal-index">01</span> Quais dados coletamos
          </h2>
          <p>
            Adotamos o princípio da <strong>minimização de dados</strong>: coletamos
            apenas o estritamente necessário para o funcionamento da plataforma.
          </p>
          <ul className="paper-check-list">
            <li>
              <strong>Visitantes sem conta:</strong> não exigimos cadastro nem dados
              pessoais. O checklist de estudo é salvo apenas no próprio navegador.
            </li>
            <li>
              <strong>Estudantes com conta:</strong> nome, endereço de e-mail, senha
              armazenada com hash criptográfico (<code>bcrypt</code>) e itens marcados
              nos checklists de preparação.
            </li>
            <li>
              <strong>Formulário de contato:</strong> nome, e-mail, assunto e conteúdo
              da mensagem enviada voluntariamente por você.
            </li>
          </ul>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">02</span> Proteção de crianças e adolescentes
          </h2>
          <p>
            O PreparOlímpia é voltado para estudantes do Ensino Fundamental e Médio.
            Em respeito ao art. 14 da LGPD:
          </p>
          <ul className="paper-check-list">
            <li>
              Não exigimos dados pessoais sensíveis (como CPF, endereço, telefone,
              escola ou fotos) para usar a plataforma.
            </li>
            <li>
              Não exibimos publicidade direcionada, não criamos perfis comportamentais
              e não compartilhamos dados com corretores ou anunciantes.
            </li>
            <li>
              Recomendamos que estudantes menores de 12 anos utilizem a plataforma e
              eventual cadastro com conhecimento e acompanhamento de pais ou
              responsáveis legais.
            </li>
          </ul>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">03</span> Cookies e armazenamento local
          </h2>
          <p>
            Usamos apenas recursos essenciais para manter a sessão e o progresso de
            estudo funcionando corretamente:
          </p>
          <div className="legal-table-wrap">
            <table className="legal-table">
              <thead>
                <tr>
                  <th>Nome</th>
                  <th>Tipo</th>
                  <th>Finalidade</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>
                    <code>preparolimpia_session</code>
                  </td>
                  <td>Cookie essencial (HttpOnly)</td>
                  <td>
                    Mantém sua sessão autenticada com segurança. Inacessível por
                    scripts JavaScript no navegador.
                  </td>
                </tr>
                <tr>
                  <td>
                    <code>preparolimpia_checklist_v1</code>
                  </td>
                  <td>localStorage</td>
                  <td>
                    Guarda localmente os tópicos marcados nos checklists mesmo sem
                    login.
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <p className="legal-note">
            Quando a verificação anti-robô (Cloudflare Turnstile) estiver ativa em
            formulários, o serviço processa dados técnicos mínimos apenas para impedir
            uso automatizado abusivo.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">04</span> Como protegemos seus dados
          </h2>
          <p>
            Aplicamos boas práticas de segurança da informação em toda a plataforma:
            senhas protegidas com hash <code>bcrypt</code>, sessão via cookie{" "}
            <code>HttpOnly</code>, <code>Secure</code> (em produção) e{" "}
            <code>SameSite=Lax</code>, cabeçalhos HTTP de segurança (CSP, HSTS,
            nosniff), limitação de taxa contra força bruta e proteção CSRF.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">05</span> Seus direitos (Art. 18 da LGPD)
          </h2>
          <p>
            A qualquer momento, você (ou seu responsável legal) pode solicitar:
          </p>
          <ul className="paper-check-list">
            <li>Confirmação e acesso aos dados associados à sua conta.</li>
            <li>Correção de dados incompletos, inexatos ou desatualizados.</li>
            <li>Exclusão da conta e dos dados pessoais armazenados.</li>
            <li>Revogação de consentimento para comunicações de contato.</li>
          </ul>
          <p>
            Para exercer qualquer um desses direitos, envie uma solicitação pelo{" "}
            <Link to="/contato" className="legal-paper-link">
              formulário de contato
            </Link>{" "}
            selecionando o assunto <strong>Privacidade / LGPD</strong>.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">06</span> Links externos
          </h2>
          <p>
            As páginas de olimpíadas e provas antigas direcionam para portais oficiais
            de terceiros. Ao acessar um site externo, passam a valer as políticas de
            privacidade daquele portal.
          </p>
        </section>
      </article>

      <div className="soon-actions left-aligned">
        <Link to="/termos" className="btn-back">
          <LuShieldCheck className="inline-icon" aria-hidden="true" />
          <span>Ler Termos de Uso</span>
        </Link>
        <Link to="/contato" className="btn-gold">
          <LuMail className="inline-icon" aria-hidden="true" />
          <span>Falar sobre Privacidade</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
      </div>
    </section>
  );
}
