import { Router } from "express";
import { z } from "zod";
import { sanitizeText, verifyTurnstileToken } from "../lib/security.js";
import { requireDatabase } from "../middleware/auth.js";
import { contactLimiter } from "../middleware/rateLimit.js";
import { CONTACT_SUBJECTS, ContactMessage } from "../models/ContactMessage.js";

export const contactRouter = Router();

const contactSchema = z.object({
  name: z
    .string()
    .trim()
    .min(2, "Informe seu nome (mínimo 2 caracteres).")
    .max(100, "Nome muito longo."),
  email: z
    .string()
    .trim()
    .email("Informe um endereço de e-mail válido.")
    .max(160, "E-mail muito longo.")
    .toLowerCase(),
  subject: z.enum(CONTACT_SUBJECTS).default("duvida"),
  message: z
    .string()
    .trim()
    .min(10, "Escreva uma mensagem com pelo menos 10 caracteres.")
    .max(2000, "Mensagem muito longa (máximo 2000 caracteres)."),
  consentLgpd: z
    .boolean()
    .refine((value) => value === true, {
      message: "Confirme o aceite da Política de Privacidade para enviar.",
    }),
  // Campo honeypot: bots costumam preencher; usuários reais deixam vazio.
  website: z.string().max(200).optional(),
  turnstileToken: z.string().max(4096).optional(),
});

contactRouter.post("/", contactLimiter, async (req, res, next) => {
  const parsed = contactSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados do formulário inválidos.",
    });
    return;
  }

  // Honeypot preenchido: responde sucesso silencioso sem gravar spam.
  if (parsed.data.website && parsed.data.website.trim().length > 0) {
    res.status(201).json({
      ok: true,
      message: "Mensagem recebida com sucesso. Obrigado pelo contato!",
    });
    return;
  }

  const turnstile = await verifyTurnstileToken(parsed.data.turnstileToken, req.ip);
  if (!turnstile.ok) {
    res.status(400).json({ error: turnstile.error });
    return;
  }

  requireDatabase(req, res, async () => {
    try {
      const cleanName = sanitizeText(parsed.data.name);
      const cleanMessage = sanitizeText(parsed.data.message);

      if (cleanName.length < 2 || cleanMessage.length < 10) {
        res.status(400).json({
          error: "Preencha nome e mensagem com texto válido.",
        });
        return;
      }

      await ContactMessage.create({
        name: cleanName,
        email: parsed.data.email,
        subject: parsed.data.subject,
        message: cleanMessage,
        consentLgpd: true,
        status: "new",
      });

      res.status(201).json({
        ok: true,
        message: "Mensagem enviada com sucesso. Obrigado pelo contato!",
      });
    } catch (err) {
      next(err);
    }
  });
});
