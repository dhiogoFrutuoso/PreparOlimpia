import { v2 as cloudinary } from "cloudinary";
import { env } from "../config/env.js";

let configured = false;

export const MAX_IMAGE_UPLOAD_BYTES = 2 * 1024 * 1024; // 2 MB reais após decodificação

const ALLOWED_IMAGE_MIME_TYPES = ["png", "jpeg", "webp", "gif"] as const;
type AllowedImageSubtype = (typeof ALLOWED_IMAGE_MIME_TYPES)[number];

const IMAGE_DATA_URI_REGEX =
  /^data:image\/([a-z0-9.+-]+);base64,([A-Za-z0-9+/=\s]+)$/i;

export function isCloudinaryConfigured(): boolean {
  return Boolean(
    env.cloudinaryCloudName && env.cloudinaryApiKey && env.cloudinaryApiSecret
  );
}

function ensureConfigured(): void {
  if (configured) return;
  cloudinary.config({
    cloud_name: env.cloudinaryCloudName,
    api_key: env.cloudinaryApiKey,
    api_secret: env.cloudinaryApiSecret,
    secure: true,
  });
  configured = true;
}

function matchesMagicBytes(buffer: Buffer, subtype: AllowedImageSubtype): boolean {
  switch (subtype) {
    case "png":
      // 89 50 4E 47 0D 0A 1A 0A
      return (
        buffer.length >= 8 &&
        buffer[0] === 0x89 &&
        buffer[1] === 0x50 &&
        buffer[2] === 0x4e &&
        buffer[3] === 0x47 &&
        buffer[4] === 0x0d &&
        buffer[5] === 0x0a &&
        buffer[6] === 0x1a &&
        buffer[7] === 0x0a
      );
    case "jpeg":
      // FF D8 FF
      return (
        buffer.length >= 3 &&
        buffer[0] === 0xff &&
        buffer[1] === 0xd8 &&
        buffer[2] === 0xff
      );
    case "gif":
      // GIF87a ou GIF89a
      return (
        buffer.length >= 6 &&
        buffer[0] === 0x47 &&
        buffer[1] === 0x49 &&
        buffer[2] === 0x46 &&
        buffer[3] === 0x38 &&
        (buffer[4] === 0x37 || buffer[4] === 0x39) &&
        buffer[5] === 0x61
      );
    case "webp":
      // RIFF....WEBP
      return (
        buffer.length >= 12 &&
        buffer[0] === 0x52 &&
        buffer[1] === 0x49 &&
        buffer[2] === 0x46 &&
        buffer[3] === 0x46 &&
        buffer[8] === 0x57 &&
        buffer[9] === 0x45 &&
        buffer[10] === 0x42 &&
        buffer[11] === 0x50
      );
  }
}

export type ImageDataUriValidationResult =
  | { ok: true; mime: `image/${AllowedImageSubtype}`; bytes: number }
  | { ok: false; error: string };

export function validateImageDataUri(dataUri: string): ImageDataUriValidationResult {
  const trimmed = dataUri.trim();
  const match = IMAGE_DATA_URI_REGEX.exec(trimmed);
  if (!match) {
    return {
      ok: false,
      error: "Formato de imagem inválido. Envie PNG, JPEG, WEBP ou GIF em base64.",
    };
  }

  const subtypeRaw = match[1].toLowerCase();
  if (subtypeRaw === "svg+xml") {
    return {
      ok: false,
      error: "Upload de SVG não é permitido por segurança. Envie PNG, JPEG, WEBP ou GIF.",
    };
  }

  if (!(ALLOWED_IMAGE_MIME_TYPES as readonly string[]).includes(subtypeRaw)) {
    return {
      ok: false,
      error: "Formato não suportado. Envie PNG, JPEG, WEBP ou GIF.",
    };
  }

  const subtype = subtypeRaw as AllowedImageSubtype;
  const cleanedBase64 = match[2].replace(/\s+/g, "");
  if (!cleanedBase64 || cleanedBase64.length % 4 !== 0 || !/^[A-Za-z0-9+/]*={0,2}$/.test(cleanedBase64)) {
    return {
      ok: false,
      error: "Conteúdo base64 da imagem inválido.",
    };
  }

  const buffer = Buffer.from(cleanedBase64, "base64");
  if (buffer.byteLength === 0) {
    return {
      ok: false,
      error: "Imagem vazia.",
    };
  }

  if (buffer.byteLength > MAX_IMAGE_UPLOAD_BYTES) {
    return {
      ok: false,
      error: "Imagem muito grande. O tamanho máximo permitido é de 2 MB.",
    };
  }

  if (!matchesMagicBytes(buffer, subtype)) {
    return {
      ok: false,
      error: "Assinatura binária incompatível com o formato de imagem declarado.",
    };
  }

  return {
    ok: true,
    mime: `image/${subtype}`,
    bytes: buffer.byteLength,
  };
}

export function isValidImageDataUri(dataUri: string): boolean {
  return validateImageDataUri(dataUri).ok;
}

export async function uploadQuestionFigure(
  dataUri: string,
  publicName?: string
): Promise<{ url: string; publicId: string; width?: number; height?: number }> {
  if (!isCloudinaryConfigured()) {
    throw new Error("Cloudinary não está configurado neste ambiente.");
  }

  const validation = validateImageDataUri(dataUri);
  if (!validation.ok) {
    throw new Error(validation.error);
  }

  ensureConfigured();

  const safeSlug = (publicName || "figura")
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9-]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 48);

  const uniqueSuffix = `${Date.now().toString(36)}`;

  const result = await cloudinary.uploader.upload(dataUri.trim(), {
    folder: env.cloudinaryFolder || "preparolimpia/questions",
    public_id: `${safeSlug || "figura"}-${uniqueSuffix}`,
    resource_type: "image",
    overwrite: false,
    allowed_formats: ["png", "jpg", "jpeg", "webp", "gif"],
    transformation: [{ quality: "auto", fetch_format: "auto" }],
  });

  return {
    url: result.secure_url,
    publicId: result.public_id,
    width: result.width,
    height: result.height,
  };
}
