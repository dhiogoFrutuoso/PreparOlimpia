export interface ObafogLesson {
  id: string;
  title: string;
  durationMinutes: number;
  summary: string;
  keyPoints: string[];
  practicalTip: string;
}

export interface ObafogCourse {
  slug: string;
  number: string;
  title: string;
  category: "Regulamento e Conduta" | "Segurança" | "Pontuação e Estratégia" | "Construção de Foguetes";
  levels: string;
  shortDescription: string;
  overview: string;
  lessons: ObafogLesson[];
}

export const OBAFOG_COURSES: ObafogCourse[] = [
  {
    slug: "conduta-e-regras",
    number: "01",
    title: "Conduta, Regras e Dia da Prova na OBAFOG",
    category: "Regulamento e Conduta",
    levels: "Todos os níveis (1 a 4)",
    shortDescription:
      "Como se comportar na pista, organização da equipe, medições válidas e o que pode desclassificar um lançamento.",
    overview:
      "Muitas equipes perdem medalha não por falta de alcance, mas por descumprir detalhes do regulamento ou se desorganizar no dia do lançamento. Este curso cobre toda a postura esperada na OBAFOG.",
    lessons: [
      {
        id: "conduta-pista",
        title: "Como se comportar na área de lançamento",
        durationMinutes: 10,
        summary:
          "Disciplina de pista, divisão de funções na equipe e comunicação clara com o professor aplicador.",
        keyPoints: [
          "Defina papéis antes de ir para o campo: quem prepara o foguete, quem opera a base/bomba e quem registra o alcance e o vento.",
          "Nunca corra para pegar o foguete antes da autorização do professor aplicador.",
          "Mantenha todos os materiais organizados em uma caixa ou mochila fora da linha de lançamento.",
          "Trate outras equipes com respeito e não toque na base ou nos protótipos de colegas sem autorização.",
        ],
        practicalTip:
          "Faça uma simulação completa do protocolo de lançamento na escola antes do dia oficial para evitar nervosismo.",
      },
      {
        id: "regulamento-materiais",
        title: "Materiais permitidos e critérios de desclassificação",
        durationMinutes: 12,
        summary:
          "O que o regulamento exige em cada nível e erros que anulam o alcance obtido.",
        keyPoints: [
          "Verifique sempre a edição atual do regulamento oficial no portal da OBA/OBAFOG antes de montar o protótipo final.",
          "Materiais rígidos ou pontiagudos na coifa (como metal ou ponta dura sem proteção) podem reprovar a vistoria de segurança.",
          "Respeite rigorosamente o tipo de propulsão do seu nível (ar, água+ar, vinagre+bicarbonato ou propelente sólido regulamentado).",
          "O alcance válido é medido em linha reta do ponto de lançamento até o primeiro ponto de impacto no solo — rolamento posterior não conta.",
        ],
        practicalTip:
          "Leve sempre um foguete reserva idêntico ao titular para o caso de dano na aleta ou no cone durante o transporte.",
      },
      {
        id: "registro-lancamentos",
        title: "Como registrar e validar seus lançamentos",
        durationMinutes: 8,
        summary:
          "Documentação, conferência de trena e critério de escolha da melhor marca.",
        keyPoints: [
          "Confirme com o professor aplicador quantos lançamentos oficiais são permitidos na etapa escolar.",
          "Anote o ângulo usado, condições de vento e distância alcançada em cada tentativa para ajustar a próxima.",
          "Marque o ponto exato do primeiro toque no chão antes de recolher o foguete para medição sem erro.",
        ],
        practicalTip:
          "Use uma trena longa ou marcações prévias a cada 10 metros no campo para agilizar e conferir a medição.",
      },
    ],
  },
  {
    slug: "metodos-de-seguranca",
    number: "02",
    title: "Métodos de Segurança Obrigatórios",
    category: "Segurança",
    levels: "Todos os níveis (1 a 4)",
    shortDescription:
      "Área de lançamento, afastamento mínimo, pressão segura, EPIs e o que fazer se o foguete falhar na base.",
    overview:
      "Segurança é regra inegociável na OBAFOG. Garrafas pressurizadas e reações químicas armazenam energia real e exigem procedimento técnico em todos os testes.",
    lessons: [
      {
        id: "escolha-do-local",
        title: "Escolha e isolamento da área de lançamento",
        durationMinutes: 10,
        summary:
          "Critérios mínimos para definir um campo seguro de testes e prova.",
        keyPoints: [
          "Escolha um terreno amplo, aberto e plano, longe de fiação elétrica, telhados, carros, ruas e áreas com circulação de pessoas.",
          "Estabeleça uma zona de exclusão atrás e nas laterais da base; espectadores devem ficar atrás da linha de segurança.",
          "Nunca lance na direção de pessoas, animais, prédios ou contra vento muito forte que desvie o foguete para fora do campo.",
        ],
        practicalTip:
          "Antes de cada disparo, faça uma varredura visual de 360° e anuncie a contagem regressiva em voz alta (5, 4, 3, 2, 1).",
      },
      {
        id: "pressao-epis-supervisao",
        title: "Pressão segura, EPIs e supervisão obrigatória",
        durationMinutes: 12,
        summary:
          "Limites físicos das garrafas PET, proteção ocular e papel do professor responsável.",
        keyPoints: [
          "Use apenas garrafas PET de refrigerante (carbonatadas) em perfeito estado, sem vincos, amassados, rachaduras ou aquecimento prévio.",
          "Nunca reutilize uma garrafa que já sofreu impacto forte no bocal ou deformação visível.",
          "Use óculos de proteção durante a pressurização e o preparo de vinagre com bicarbonato (Modelo 4).",
          "Acione o gatilho sempre à distância por corda ou linha firme, nunca ficando debruçado sobre o foguete pressurizado.",
        ],
        practicalTip:
          "Inspecione a base lançadora antes de cada sessão: braçadeiras, vedações e travas frouxas causam disparos involuntários.",
      },
      {
        id: "protocolo-aborto",
        title: "Protocolo de falha e aborto de lançamento",
        durationMinutes: 8,
        summary:
          "O que fazer quando o gatilho não dispara ou o foguete fica preso sob pressão.",
        keyPoints: [
          "Se o foguete pressurizado não sair ao puxar o gatilho, NÃO se aproxime imediatamente.",
          "Aguarde sob orientação do professor responsável e despressurize lentamente pela válvula da bomba ou aguarde o alívio seguro.",
          "Nunca olhe de cima para o bocal do foguete nem aponte o corpo na direção da trajetória.",
        ],
        practicalTip:
          "Combine o protocolo de aborto com a equipe antes do primeiro lançamento — improviso sob pressão gera acidentes.",
      },
    ],
  },
  {
    slug: "maximo-de-pontos",
    number: "03",
    title: "Como Pegar o Máximo de Pontos Possível",
    category: "Pontuação e Estratégia",
    levels: "Todos os níveis (1 a 4)",
    shortDescription:
      "Centro de massa vs centro de pressão, ângulo ótimo de lançamento, aerodinâmica e método científico de testes.",
    overview:
      "Alcançar distâncias de medalha de ouro depende de física aplicada e testes controlados, não de sorte. Aprenda as alavancas que mais aumentam o alcance real.",
    lessons: [
      {
        id: "estabilidade-cm-cp",
        title: "Estabilidade em voo: Centro de Massa (CM) à frente do Centro de Pressão (CP)",
        durationMinutes: 15,
        summary:
          "Por que foguetes dão piruetas no ar e como garantir trajetória reta.",
        keyPoints: [
          "O Centro de Massa (CM) deve ficar sempre mais próximo da ponta (coifa) do que o Centro de Pressão aerodinâmico (CP).",
          "Coloque massa controlada na ponta (ex.: massa de modelar dentro da coifa macia) para deslocar o CM para frente.",
          "Use 3 ou 4 aletas idênticas, perfeitamente simétricas (120° ou 90°) e alinhadas ao eixo longitudinal — aletas tortas fazem o foguete girar e perder energia.",
          "Faça o teste do barbante (swing test) antes do lançamento para validar se o foguete aponta sempre o nariz para a direção do movimento.",
        ],
        practicalTip:
          "Um foguete ligeiramente mais pesado na ponta que voa reto sempre vai muito mais longe do que um foguete leve que gira no ar.",
      },
      {
        id: "angulo-vento-vedacao",
        title: "Ângulo ótimo, ajuste ao vento e vedação perfeita",
        durationMinutes: 12,
        summary:
          "Por que 45° nem sempre é o melhor ângulo na prática e como eliminar perdas de pressão.",
        keyPoints: [
          "No vácuo o ângulo máximo é 45°, mas com resistência do ar o ângulo ótimo para foguetes PET costuma ficar entre 38° e 44°.",
          "Com vento contra, reduza levemente o ângulo (35°–40°) para cortar melhor o ar; com vento a favor, aproxime de 45°.",
          "Qualquer microvazamento na vedação da base ou no bocal reduz drasticamente a pressão de partida e o empuxo.",
          "Deixe a superfície externa lisa, sem dobras de fita soltas que geram arrasto aerodinâmico.",
        ],
        practicalTip:
          "Use um transferidor fixado na base lançadora para repetir exatamente o mesmo ângulo entre um teste e outro.",
      },
      {
        id: "planilha-de-testes",
        title: "Método científico de testes para bater seu recorde",
        durationMinutes: 10,
        summary:
          "Mude apenas uma variável por vez e encontre a combinação campeã.",
        keyPoints: [
          "Nunca mude peso na ponta, volume de água e ângulo ao mesmo tempo — senão você não sabe o que melhorou ou piorou.",
          "Anote em uma tabela simples: Nº do teste, massa da ponta, volume de água/propelente, pressão/reação, ângulo e alcance (m).",
          "Repita a melhor configuração pelo menos 3 vezes para confirmar consistência antes do dia da prova.",
        ],
        practicalTip:
          "Consistência vence picos isolados: ajuste o foguete para repetir bons alcances sem desmontar no impacto.",
      },
    ],
  },
  {
    slug: "modelos-1-e-2-canudo-papel",
    number: "04",
    title: "Como Fazer o Foguete — Modelos 1 e 2 (Canudo e Papel)",
    category: "Construção de Foguetes",
    levels: "Níveis 1 e 2 · 1º ao 5º ano (EF)",
    shortDescription:
      "Passo a passo de montagem, vedação da ponta, alinhamento de aletas e ajuste de impulso por ar comprimido.",
    overview:
      "Voltado para estudantes do Ensino Fundamental I. Ensina a construir foguetes de canudo (Modelo 1) e de papel em tubo lançador (Modelo 2) com máxima eficiência e leveza.",
    lessons: [
      {
        id: "materiais-montagem-m1-m2",
        title: "Materiais e montagem do corpo e da ponta",
        durationMinutes: 12,
        summary:
          "Como enrolar o corpo no diâmetro certo sem travar no tubo lançador.",
        keyPoints: [
          "Enrole o papel firme em volta do tubo lançador, deixando folga mínima para deslizar livremente sem escapar ar em excesso.",
          "Vede completamente a extremidade superior (cone) com fita adesiva — qualquer furo na ponta derruba o alcance pela metade.",
          "Arredonde ou proteja a ponta com papel macio/massa leve para absorver impactos e melhorar o equilíbrio.",
        ],
        practicalTip:
          "Sopre levemente no foguete tampando a ponta: se sentir ar escapando pelas dobras, reforce a vedação com fita fina.",
      },
      {
        id: "aletas-lancamento-m1-m2",
        title: "Aletas simétricas e técnica de lançamento",
        durationMinutes: 10,
        summary:
          "Corte uniforme das aletas e constância na inclinação do tubo.",
        keyPoints: [
          "Recorte 3 ou 4 aletas exatamente do mesmo tamanho usando um molde de cartolina.",
          "Cole as aletas bem na base do foguete, retas em relação ao corpo, sem incliná-las para os lados.",
          "Teste lançamentos em 30°, 45° e 60° e compare qual ângulo rende maior distância média.",
        ],
        practicalTip:
          "Aletas grandes demais criam arrasto desnecessário; pequenas e bem alinhadas costumam voar mais longe.",
      },
    ],
  },
  {
    slug: "modelo-3-pet-agua-ar",
    number: "05",
    title: "Como Fazer o Foguete — Modelo 3 (Garrafa PET Água e Ar)",
    category: "Construção de Foguetes",
    levels: "Nível 3 · 6º ao 9º ano (EF)",
    shortDescription:
      "Construção do foguete de garrafa PET, base lançadora, fração ótima de água e ajuste de pressão.",
    overview:
      "O clássico foguete de água e ar comprimido (3ª Lei de Newton). Aqui você aprende a montar um protótipo aerodinâmico, vedado e estável para o Nível 3.",
    lessons: [
      {
        id: "corpo-coifa-aletas-m3",
        title: "Montagem do corpo, coifa aerodinâmica e aletas",
        durationMinutes: 15,
        summary:
          "Como transformar duas garrafas PET em um foguete reto e resistente.",
        keyPoints: [
          "Use uma garrafa PET intacta como tanque de pressão (nunca fure ou corte a garrafa que receberá pressão).",
          "Corte a parte superior de uma segunda garrafa para formar a saia e a coifa aerodinâmica, adicionando lastro macio na ponta.",
          "Faça 3 ou 4 aletas leves (placa de pasta polionda, papelão plastificado ou acetato firme) fixadas na saia, nunca colando com cola quente diretamente no tanque pressurizado.",
        ],
        practicalTip:
          "Nunca use cola quente ou solvente forte direto na parede da garrafa pressurizada: o calor enfraquece o plástico PET.",
      },
      {
        id: "fracao-agua-base-m3",
        title: "Fração ótima de água, base lançadora e testes",
        durationMinutes: 15,
        summary:
          "Por que encher demais de água piora o voo e como achar o ponto ideal.",
        keyPoints: [
          "Água demais deixa o foguete pesado e sobra pouco espaço para ar comprimido; água de menos reduz a massa ejetada.",
          "Comece testando 1/3 do volume total da garrafa (ex.: ~650 ml em garrafa de 2 L) e compare com 1/4 e 2/5 mantendo a mesma pressão.",
          "Garanta que o anel de vedação da base (borracha/tubo PVC) esteja justo e lubrificado com água para soltar sem travar.",
        ],
        practicalTip:
          "Meça o volume de água sempre com um copo medidor graduado para conseguir reproduzir seu melhor lançamento.",
      },
    ],
  },
  {
    slug: "modelo-4-pet-reacao-quimica",
    number: "06",
    title: "Como Fazer o Foguete — Modelo 4 (Vinagre e Bicarbonato)",
    category: "Construção de Foguetes",
    levels: "Nível 4 · Ensino Médio",
    shortDescription:
      "Estequiometria do CO₂, cápsula de liberação retardada, vedação do bocal e disparo remoto seguro.",
    overview:
      "O Modelo 4 combina química (produção controlada de CO₂) com engenharia mecânica de vedação e gatilho. Veja como montar, dosar e lançar com máxima segurança e alcance.",
    lessons: [
      {
        id: "estequiometria-m4",
        title: "Estequiometria e proporção entre vinagre e bicarbonato",
        durationMinutes: 15,
        summary:
          "Entenda a reação ácido-base para maximizar geração de gás sem desperdiçar massa.",
        keyPoints: [
          "O ácido acético do vinagre reage com o bicarbonato de sódio produzindo acetato de sódio, água e gás carbônico (CO₂), que pressuriza a garrafa.",
          "Excesso de líquido aumenta a massa morta; excesso de bicarbonato sem ácido suficiente não gera mais gás.",
          "Use uma tabela experimental testando diferentes razões de volume de vinagre e gramas de bicarbonato (sempre respeitando os limites do regulamento e a pressão segura da garrafa).",
        ],
        practicalTip:
          "Pese o bicarbonato em balança digital de cozinha e meça o vinagre em proveta/copo graduado para ter repetibilidade real.",
      },
      {
        id: "capsula-vedacao-gatilho-m4",
        title: "Sistema de retardo, vedação e gatilho seguro",
        durationMinutes: 15,
        summary:
          "Como iniciar a reação somente quando o foguete já estiver travado na base.",
        keyPoints: [
          "Separe o bicarbonato do vinagre até travar o foguete na base (usando envelope/cápsula interna ou compartimento que se mistura ao inverter/agitar com segurança).",
          "Verifique a vedação total do bocal na base antes da mistura para não perder CO₂.",
          "Acione o disparo à distância pela linha do gatilho assim que atingir a pressão de teste estipulada pela equipe.",
        ],
        practicalTip:
          "Faça os primeiros testes com doses reduzidas para validar vedação e gatilho antes de buscar alcance máximo.",
      },
    ],
  },
  {
    slug: "modelos-5-6-7-avancados",
    number: "07",
    title: "Modelos 5, 6 e 7 — Sólida, Multiestágio e Eletrônica",
    category: "Construção de Foguetes",
    levels: "Nível 4 e Superior",
    shortDescription:
      "Propulsão sólida regulamentada, acoplamento/separação de estágios, paraquedas e altimetria embarcada.",
    overview:
      "Roteiro introdutório para projetos avançados da OBAFOG que exigem ignição remota, mecanismos de separação, recuperação vertical por paraquedas e telemetria.",
    lessons: [
      {
        id: "propulsao-solida-m5",
        title: "Modelo 5: Estrutura e ignição remota segura",
        durationMinutes: 15,
        summary:
          "Cuidados estruturais, curva de empuxo e requisitos obrigatórios de supervisão.",
        keyPoints: [
          "Utilize apenas motores/propelentes rigorosamente permitidos pelo regulamento oficial da OBAFOG e sob supervisão direta de responsável habilitado.",
          "Projete a fuselagem para suportar calor na seção traseira e forças axiais altas durante a queima.",
          "Use ignição elétrica remota com chave de segurança e distância regulamentar.",
        ],
        practicalTip:
          "Simule o centro de massa com o motor carregado e vazio (após a queima) para garantir estabilidade em toda a trajetória.",
      },
      {
        id: "multiestagio-paraquedas-m6-m7",
        title: "Modelos 6 e 7: Multiestágio, paraquedas e eletrônica",
        durationMinutes: 15,
        summary:
          "Redução de massa morta em voo, acionamento de recuperação e leitura de apogeu.",
        keyPoints: [
          "Em foguetes multiestágio (Modelo 6), o alinhamento coaxial entre estágios e o mecanismo confiável de desacoplamento são os pontos críticos.",
          "No Modelo 7, dimensione o paraquedas para uma velocidade de descida suave sem derivar excessivamente com o vento.",
          "Calibre sensores barométricos/altímetros no solo antes do voo e proteja a eletrônica contra vibração e impacto no pouso.",
        ],
        practicalTip:
          "Teste a abertura do paraquedas e o registro do altímetro em solo antes de integrar ao voo completo.",
      },
    ],
  },
];

export function getObafogCourseBySlug(slug: string): ObafogCourse | undefined {
  return OBAFOG_COURSES.find((c) => c.slug === slug);
}
