import {
  LuArrowLeft,
  LuExternalLink,
  LuLightbulb,
  LuShieldAlert,
} from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";

interface RocketModelGuide {
  number: string;
  title: string;
  levels: string;
  propulsion: string;
  focus: string;
  challenge: string;
}

const ROCKET_MODELS: RocketModelGuide[] = [
  {
    number: "01",
    title: "Modelo 1 — Foguete de canudo",
    levels: "Nível 1 · 1º ao 3º ano (EF)",
    propulsion: "Ar comprimido (sopro ou bomba manual simples)",
    focus: "Vedação do cone, alinhamento de aletas e inclinação inicial de lançamento.",
    challenge:
      "Compare dois formatos de cone e registre qual voa mais reto e alcança maior distância.",
  },
  {
    number: "02",
    title: "Modelo 2 — Foguete de papel",
    levels: "Nível 2 · 4º e 5º anos (EF)",
    propulsion: "Ar comprimido em tubo lançador",
    focus: "Peso equilibrado na ponta, simetria das aletas e constância na pressão do impulso.",
    challenge:
      "Teste três ângulos de lançamento (30°, 45° e 60°) e anote a média de alcance de cada um.",
  },
  {
    number: "03",
    title: "Modelo 3 — Garrafa PET com água e ar",
    levels: "Nível 3 · 6º ao 9º ano (EF)",
    propulsion: "Água e ar comprimido (3ª Lei de Newton)",
    focus: "Fração ideal de água, pressão da bomba, centro de massa acima do centro de pressão e estanqueidade da base.",
    challenge:
      "Varie a quantidade de água (1/4, 1/3 e 1/2 da garrafa) mantendo a mesma pressão e compare os alcances.",
  },
  {
    number: "04",
    title: "Modelo 4 — Garrafa PET com reação química",
    levels: "Nível 4 · Ensino Médio",
    propulsion: "Vinagre e bicarbonato de sódio (pressurização por CO₂)",
    focus: "Estequiometria da reação, vedação do bocal, segurança no afastamento e controle de ângulo.",
    challenge:
      "Monte uma tabela relacionando volume de vinagre, massa de bicarbonato, tempo de reação e alcance.",
  },
  {
    number: "05",
    title: "Modelo 5 — Propulsão sólida",
    levels: "Nível 4 · Ensino Médio",
    propulsion: "Combustível sólido regulamentado",
    focus: "Estrutura rígida, ignição remota segura e supervisão rigorosa de professor responsável.",
    challenge:
      "Estude empuxo específico, curva de empuxo e estabilidade aerodinâmica antes de projetar o protótipo.",
  },
  {
    number: "06",
    title: "Modelo 6 — Foguete multiestágio",
    levels: "Níveis 3, 4 e Superior",
    propulsion: "Estágios acoplados com separação em voo",
    focus: "Mecanismo de desacoplamento, alinhamento entre estágios e redução de massa morta.",
    challenge:
      "Analise como a separação de um estágio altera a velocidade final e o alcance horizontal.",
  },
  {
    number: "07",
    title: "Modelo 7 — Paraquedas e eletrônica embarcada",
    levels: "Níveis 3, 4 e Superior",
    propulsion: "Lançamento vertical com recuperação e telemetria",
    focus: "Medição de apogeu (altímetro/barômetro), acionamento de paraquedas e registro de dados de voo.",
    challenge:
      "Programe ou valide um sistema de leitura de altitude e estime a velocidade de descida com o paraquedas.",
  },
];

const OBAFOG_CHECKLIST = [
  "Conferi o regulamento oficial atualizado do modelo correspondente ao meu nível.",
  "Identifiquei a diferença entre centro de massa (CM) e centro de pressão (CP) do foguete.",
  "Testei a simetria e fixação das aletas para evitar desvios em voo.",
  "Defini um local aberto, plano e seguro para os lançamentos de teste.",
  "Mantive distância mínima de segurança e supervisão de um adulto ou professor responsável.",
  "Registrei ângulo, proporção de propelente/água e alcance de pelo menos 3 testes.",
];

export function ObafogAtividadesPage() {
  const { isKeyChecked, toggleChecklistKey, user } = useAuth();

  return (
    <section className="view active editorial-section" aria-labelledby="obafog-ativ-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
          { label: "OBAFOG" },
        ]}
      />

      <header className="page-intro page-intro-split">
        <div>
          <h1 id="obafog-ativ-title">OBAFOG — Roteiros e Desafios</h1>
          <p>
            Guia prático organizado por modelo oficial da Olimpíada Brasileira de
            Foguetes (antiga MOBFOG), com foco em física aplicada, testes
            controlados e segurança nos lançamentos.
          </p>
        </div>
        <Link
          to="/olimpiadas/obafog/provas"
          className="btn-outline-light portal-direct-link"
        >
          <span>Regulamentos oficiais</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </Link>
      </header>

      <div className="state-band obafog-safety-note" role="note">
        <div className="obafog-safety-head">
          <LuShieldAlert aria-hidden="true" />
          <h2 className="state-heading">Segurança em primeiro lugar</h2>
        </div>
        <p>
          Lançamentos de foguetes experimentais — especialmente os modelos
          pressurizados, químicos ou de propulsão sólida — devem ser realizados
          em área aberta, afastada de pessoas, fios elétricos e telhados, sempre
          sob supervisão de um professor ou responsável e seguindo as regras do
          regulamento oficial.
        </p>
      </div>

      <div className="section-block">
        <h2 className="section-heading">Modelos e roteiros de estudo</h2>
        <ul className="topic-index-list obafog-models-list">
          {ROCKET_MODELS.map((model) => (
            <li key={model.number} className="obafog-model-row">
              <span className="topic-index-num tabular-num">{model.number}</span>
              <div className="obafog-model-body">
                <div className="obafog-model-head">
                  <h3>{model.title}</h3>
                  <span className="oba-level-label">{model.levels}</span>
                </div>
                <p>
                  <strong>Propulsão:</strong> {model.propulsion}
                </p>
                <p>
                  <strong>O que observar:</strong> {model.focus}
                </p>
                <p className="obafog-challenge">
                  <strong>Desafio de treino:</strong> {model.challenge}
                </p>
              </div>
            </li>
          ))}
        </ul>
      </div>

      <div className="light-card tips-card">
        <div className="tips-header">
          <span className="bulb-icon" aria-hidden="true">
            <LuLightbulb />
          </span>
          <h2>Checklist de preparação para o lançamento</h2>
        </div>
        <ul className="checklist">
          {OBAFOG_CHECKLIST.map((item, index) => {
            const key = `obafog-ativ-${index + 1}`;
            return (
              <li key={key}>
                <label>
                  <input
                    type="checkbox"
                    checked={isKeyChecked(key)}
                    onChange={() => toggleChecklistKey(key)}
                  />
                  <span>{item}</span>
                </label>
              </li>
            );
          })}
        </ul>
        <p className="checklist-hint">
          {user
            ? "Seu progresso está sincronizado com sua conta PreparOlímpia."
            : "Seu progresso fica salvo neste navegador. Faça login para sincronizar no MongoDB."}
        </p>
      </div>

      <div className="quick-links-row">
        <Link to="/olimpiadas/obafog" className="btn-outline-light">
          <span>Guia completo da OBAFOG</span>
        </Link>
        <a
          href="https://site.oba.org.br/regulamento-oba-e-obafog"
          target="_blank"
          rel="noopener noreferrer"
          className="btn-outline-light"
        >
          <span>Portal oficial de regulamentos</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </a>
      </div>

      <div className="back-wrap">
        <Link to="/atividades/astronomia" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Astronomia e Foguetes</span>
        </Link>
      </div>
    </section>
  );
}
