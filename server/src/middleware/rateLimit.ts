import rateLimit from "express-rate-limit";

export const authGeneralLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 60,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  message: {
    error: "Muitas requisições em sequência. Aguarde alguns minutos e tente novamente.",
  },
});

export const authStrictLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 10,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  message: {
    error: "Muitas tentativas de autenticação. Aguarde 15 minutos antes de tentar novamente.",
  },
});

export const contactLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 5,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  message: {
    error: "Limite de envios atingido. Aguarde alguns minutos antes de enviar outra mensagem.",
  },
});

export const apiWriteLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 60,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  message: {
    error: "Muitas alterações em sequência. Aguarde alguns minutos e tente novamente.",
  },
});
