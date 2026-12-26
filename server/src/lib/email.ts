import { env } from "../config/env.js";

export interface TransactionalEmail {
  to: string;
  subject: string;
  text: string;
  html: string;
}

export interface EmailSendResult {
  sent: boolean;
  provider: "resend" | "none";
}

function escapeHtml(value: string): string {
  return value
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

/**
 * Interface desacoplada para e-mails transacionais.
 * - Quando RESEND_API_KEY e EMAIL_FROM estão configuradas, envia via API HTTPS do Resend.
 * - Caso contrário, opera em modo seguro sem expor tokens ou links sensíveis em produção.
 */
export async function sendTransactionalEmail(
  message: TransactionalEmail
): Promise<EmailSendResult> {
  if (env.emailProvider === "resend" && env.emailApiKey && env.emailFrom) {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 8000);

    try {
      const response = await fetch("https://api.resend.com/emails", {
        method: "POST",
        headers: {
          Authorization: `Bearer ${env.emailApiKey}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          from: env.emailFrom,
          to: [message.to],
          subject: message.subject,
          text: message.text,
          html: message.html,
        }),
        signal: controller.signal,
      });

      if (!response.ok) {
        console.error("[Email] Falha ao enviar e-mail transacional:", response.status);
        return { sent: false, provider: "resend" };
      }

      return { sent: true, provider: "resend" };
    } catch {
      console.error("[Email] Erro de rede ao enviar e-mail transacional.");
      return { sent: false, provider: "resend" };
    } finally {
      clearTimeout(timeout);
    }
  }

  // Sem provedor configurado: nunca registra links ou tokens em produção.
  if (!env.isProduction && env.emailDebugLog) {
    console.info("[Email:DEV]", {
      to: message.to,
      subject: message.subject,
      text: message.text,
    });
  } else if (!env.isProduction) {
    console.info(
      "[Email] Serviço de e-mail transacional não configurado; envio ignorado (ative EMAIL_DEBUG_LOG=true apenas em dev local para inspecionar)."
    );
  }

  return { sent: false, provider: "none" };
}

export function buildActionUrl(path: string, token: string): string {
  const url = new URL(path, `${env.appBaseUrl}/`);
  url.searchParams.set("token", token);
  return url.toString();
}

export async function sendPasswordResetEmail(params: {
  to: string;
  name: string;
  token: string;
}): Promise<EmailSendResult> {
  const resetUrl = buildActionUrl("/redefinir-senha", params.token);
  const safeName = escapeHtml(params.name);
  const safeUrl = escapeHtml(resetUrl);
  const minutes = env.passwordResetExpiresMinutes;

  return sendTransactionalEmail({
    to: params.to,
    subject: "Redefinição de senha — PreparOlímpia",
    text: [
      `Olá, ${params.name}.`,
      "",
      "Recebemos um pedido para redefinir a senha da sua conta no PreparOlímpia.",
      `Acesse o link abaixo (válido por ${minutes} minutos e de uso único):`,
      resetUrl,
      "",
      "Se você não pediu essa alteração, ignore este e-mail.",
    ].join("\n"),
    html: [
      `<p>Olá, ${safeName}.</p>`,
      "<p>Recebemos um pedido para redefinir a senha da sua conta no <strong>PreparOlímpia</strong>.</p>",
      `<p>Use o link abaixo (válido por ${minutes} minutos e de uso único):</p>`,
      `<p><a href="${safeUrl}">Redefinir minha senha</a></p>`,
      "<p>Se você não solicitou essa alteração, pode ignorar este e-mail com segurança.</p>",
    ].join(""),
  });
}

export async function sendVerificationEmail(params: {
  to: string;
  name: string;
  token: string;
}): Promise<EmailSendResult> {
  const verifyUrl = buildActionUrl("/verificar-email", params.token);
  const safeName = escapeHtml(params.name);
  const safeUrl = escapeHtml(verifyUrl);
  const hours = env.emailVerifyExpiresHours;

  return sendTransactionalEmail({
    to: params.to,
    subject: "Confirme seu e-mail — PreparOlímpia",
    text: [
      `Olá, ${params.name}.`,
      "",
      "Confirme seu endereço de e-mail para proteger sua conta no PreparOlímpia.",
      `Acesse o link abaixo (válido por ${hours} horas):`,
      verifyUrl,
      "",
      "Você pode continuar estudando normalmente mesmo enquanto verifica seu e-mail.",
    ].join("\n"),
    html: [
      `<p>Olá, ${safeName}.</p>`,
      "<p>Confirme seu endereço de e-mail para proteger sua conta no <strong>PreparOlímpia</strong>.</p>",
      `<p><a href="${safeUrl}">Confirmar meu e-mail</a></p>`,
      `<p>Este link é válido por ${hours} horas. Você pode continuar estudando normalmente enquanto verifica seu e-mail.</p>`,
    ].join(""),
  });
}
