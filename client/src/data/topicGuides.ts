export interface TopicStudyGuide {
  slug: string;
  summary: string;
  keyConcepts: string[];
  examTips: string[];
}

export const MATH_TOPIC_GUIDES: Record<string, TopicStudyGuide> = {
  algebra: {
    slug: "algebra",
    summary:
      "A Álgebra nas olimpíadas vai além de aplicar fórmulas: o foco está em reconhecer estruturas, fatorar com esperteza, comparar grandezas e testar valores pequenos para enxergar padrões.",
    keyConcepts: [
      "Produtos notáveis e fatoração",
      "Equações, sistemas e substituição de variáveis",
      "Sequências, recorrências e progressões",
      "Funções e desigualdades elementares",
    ],
    examTips: [
      "Antes de expandir tudo, verifique se a expressão já permite agrupar termos ou fatorar.",
      "Teste casos pequenos (n = 1, 2, 3) para descobrir uma regra em sequências.",
    ],
  },
  geometria: {
    slug: "geometria",
    summary:
      "Em Geometria olímpica, quase sempre a chave está em um bom desenho e na marcação clara de ângulos e comprimentos iguais. Decompor figuras em triângulos simples resolve grande parte das questões.",
    keyConcepts: [
      "Soma de ângulos, paralelismo e polígonos",
      "Congruência e semelhança de triângulos",
      "Cálculo de áreas por recorte e subtração",
      "Circunferências, cordas e teorema de Pitágoras",
    ],
    examTips: [
      "Desenhe a figura em tamanho generoso no rascunho e marque o que é dado vs. o que se pede.",
      "Quando uma área parecer difícil, calcule o total e subtraia os pedaços externos.",
    ],
  },
  combinatoria: {
    slug: "combinatoria",
    summary:
      "Combinatória treina organização mental. O segredo é escolher uma estratégia de contagem que cubra todos os casos exatamente uma vez, sem esquecer nem duplicar possibilidades.",
    keyConcepts: [
      "Princípios aditivo e multiplicativo",
      "Permutações, arranjos e combinações",
      "Contagem complementar (total menos proibidos)",
      "Princípio das casas dos pombos e invariantes",
    ],
    examTips: [
      "Resolva primeiro uma versão menor do problema para conferir se não está contando em dobro.",
      "Se o enunciado pedir 'pelo menos um', considere contar o oposto ('nenhum').",
    ],
  },
  "teoria-dos-numeros": {
    slug: "teoria-dos-numeros",
    summary:
      "Teoria dos Números investiga o comportamento dos inteiros. Questões desse tema costumam premiar quem domina fatoração em primos, critérios de divisibilidade e análise de restos.",
    keyConcepts: [
      "Divisibilidade, múltiplos e divisores",
      "Números primos e fatoração única",
      "MDC, MMC e algoritmos de divisão",
      "Paridade e aritmética dos restos",
    ],
    examTips: [
      "Em problemas com 'sobra resto', reescreva as quantidades como múltiplos subtraindo o resto.",
      "Verifique paridade (par/ímpar) e restos por 3, 4 ou 9 logo no início.",
    ],
  },
  logica: {
    slug: "logica",
    summary:
      "Raciocínio Lógico é o motor de provas como Mandacaru, Canguru e a 1ª fase da OBMEP. Diagramas, tabelas de possibilidades e eliminação passo a passo reduzem erros bobos.",
    keyConcepts: [
      "Ordenação, posicionamento e restrições",
      "Problemas de verdade e mentira",
      "Padrões visuais e sequências lógicas",
      "Dedução por exclusão e suposição controlada",
    ],
    examTips: [
      "Comece sempre pela pista mais rígida (ex.: uma posição fixa ou uma única exceção).",
      "Ao supor um cenário, siga a cadeia lógica até confirmar consistência ou encontrar contradição.",
    ],
  },
  "probabilidade-estatistica": {
    slug: "probabilidade-estatistica",
    summary:
      "As questões de Probabilidade e Estatística exigem leitura atenta de gráficos, tabelas e definição correta do espaço amostral — diferenciando eventos com e sem reposição.",
    keyConcepts: [
      "Espaço amostral e casos favoráveis",
      "Probabilidade complementar e condicional básica",
      "Médias simples e ponderadas",
      "Leitura crítica de tabelas e gráficos",
    ],
    examTips: [
      "Confirme se a soma dos pesos ou das probabilidades cobre 100% dos cenários.",
      "Em problemas de média, trabalhe com a soma total dos valores em vez de tentar 'adivinhar' números.",
    ],
  },
};
