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
              pessoais. O checklist de estudo, o progresso nas questões autorais e os
              rascunhos dissertativos ficam salvos apenas no próprio navegador.
            </li>
            <li>
              <strong>Estudantes com conta:</strong> nome, apelido público opcional,
              endereço de e-mail, status de verificação de e-mail, senha armazenada com
              hash criptográfico (<code>bcrypt</code>), itens marcados nos checklists e
              histórico de questões resolvidas.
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
                Permitimos definir um <strong>apelido público opcional</strong> em{" "}
                <Link to="/perfil" className="legal-paper-link">
                  Meu perfil
                </Link>{" "}
                para evitar a exposição de nome completo ou e-mail em futuros rankings e
                salas de estudo.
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
            Não usamos cookies de publicidade, rastreadores de terceiros nem ferramentas
            de analytics invasivo. Por utilizarmos apenas o cookie estritamente necessário
            para autenticação (e armazenamento local para seu estudo), não exibimos banner
            invasivo de cookies. Caso cookies opcionais sejam adicionados no futuro,
            pediremos consentimento explícito antes de ativá-los.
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
                    scripts JavaScript no navegador e revogável no servidor via versão
                    de sessão (<code>tokenVersion</code>).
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
                <tr>
                  <td>
                    <code>preparolimpia_question_progress_v1</code>
                  </td>
                  <td>localStorage</td>
                  <td>
                    Guarda localmente acertos e tentativas no banco de questões autorais
                    para visitantes (sincronizado na conta quando autenticado).
                  </td>
                </tr>
                <tr>
                  <td>
                    <code>preparolimpia_question_drafts_v1</code>
                  </td>
                  <td>localStorage</td>
                  <td>
                    Salva apenas no seu dispositivo os rascunhos digitados em questões
                    dissertativas.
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
            <code>SameSite=Lax</code>, revogação real de sessões no servidor com{" "}
            <code>tokenVersion</code> (ao sair, redefinir senha ou excluir conta),
            bloqueio temporário progressivo após falhas consecutivas de login, tokens de
            uso único salvos apenas como hash SHA-256 com validade curta, cabeçalhos HTTP
            de segurança (CSP, HSTS, nosniff), limitação de taxa contra força bruta e
            proteção CSRF.
          </p>
        </section>

        <section className="legal-section">
          <h2>
            <span className="legal-index">05</span> Seus direitos (Art. 18 da LGPD)
          </h2>
          <p>
            Quem possui conta pode exercer seus principais direitos diretamente em{" "}
            <Link to="/perfil" className="legal-paper-link">
              Meu perfil
            </Link>
            , sem precisar abrir chamado:
          </p>
          <ul className="paper-check-list">
            <li>
              <strong>Acesso e correção:</strong> visualize seu resumo de progresso e
              edite nome e apelido público opcional.
            </li>
            <li>
              <strong>Portabilidade / exportação:</strong> baixe uma cópia completa dos
              dados da sua conta e progresso em formato JSON (sem expor hashes de senha
              ou segredos internos).
            </li>
            <li>
              <strong>Exclusão permanente:</strong> apague definitivamente sua conta e
              seus dados pessoais mediante confirmação explícita e senha atual.
            </li>
            <li>
              <strong>Revogação e suporte:</strong> solicite revogação de consentimento
              para mensagens ou atendimento adicional para responsáveis legais.
            </li>
          </ul>
          <p>
            Para solicitações complementares ou referentes a mensagens enviadas sem
            conta, use o{" "}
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
