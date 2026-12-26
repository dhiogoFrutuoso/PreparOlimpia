import { LuArrowRight, LuMail, LuShieldCheck } from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";

export function TermosPage() {
  return (
    <section className="view active" aria-labelledby="termos-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Termos de Uso" }]}
      />

      <header className="page-intro">
        <h1 id="termos-title">Termos de Uso</h1>
        <p>
          Regras claras para utilização gratuita da plataforma, direitos autorais e
          boa convivência.
        </p>
      </header>

      <article className="paper-band legal-document">
        <p className="legal-meta">
          Última atualização: dezembro de 2026 · Uso educacional gratuito.
        </p>

        <section className="legal-section">
          <h2>
            <span className="legal-index">01</span> Uso gratuito e finalidade
          </h2>
          <p>
            O <strong>PreparOlímpia</strong> é uma plataforma educacional gratuita
            criada para apoiar a preparação de estudantes para olimpíadas do
            conhecimento, exames e concursos. Nenhum conteúdo público da plataforma
            deve ser revendido ou colocado atrás de cobrança.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">02</span> Direitos autorais e links oficiais
          </h2>
          <p>
            Seguimos boas práticas da Lei de Direitos Autorais do Brasil (Lei nº
            9.610/98):
          </p>
          <ul className="paper-check-list">
            <li>
              <strong>Sem hospedagem de provas de terceiros:</strong> os links de
              provas antigas e gabaritos redirecionam diretamente para os portais
              oficiais das instituições organizadoras.
            </li>
            <li>
              <strong>Conteúdo autoral:</strong> textos, guias e questões originais
              do banco próprio pertencem ao PreparOlímpia e podem ser usados para
              estudo individual e gratuito.
            </li>
            <li>
              <strong>Remoção ou ajuste:</strong> se identificar algum link incorreto
              ou material que precise de revisão, avise pela página de contato.
            </li>
          </ul>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">03</span> Conta do estudante e segurança
          </h2>
          <p>
            Ao criar uma conta, você se compromete a informar um e-mail válido, manter
            sua senha em sigilo e não utilizar o serviço de forma abusiva (como
            tentativas automatizadas de acesso, envio de spam ou exploração de falhas).
            Contas que violem estas regras poderão ser suspensas para proteger a
            comunidade.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">04</span> Disponibilidade e alterações
          </h2>
          <p>
            A plataforma está em evolução contínua. Recursos, páginas e estes Termos
            podem ser atualizados periodicamente para melhorar a experiência de estudo
            ou atender a requisitos legais e de segurança.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">05</span> Privacidade e contato
          </h2>
          <p>
            O tratamento de dados pessoais é detalhado em nossa{" "}
            <Link to="/privacidade" className="legal-paper-link">
              Política de Privacidade
            </Link>
            . Dúvidas ou solicitações podem ser enviadas pelo{" "}
            <Link to="/contato" className="legal-paper-link">
              formulário de contato
            </Link>
            .
          </p>
        </section>
      </article>

      <div className="soon-actions left-aligned">
        <Link to="/privacidade" className="btn-back">
          <LuShieldCheck className="inline-icon" aria-hidden="true" />
          <span>Ler Política de Privacidade</span>
        </Link>
        <Link to="/contato" className="btn-gold">
          <LuMail className="inline-icon" aria-hidden="true" />
          <span>Entrar em contato</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
      </div>
    </section>
  );
}
