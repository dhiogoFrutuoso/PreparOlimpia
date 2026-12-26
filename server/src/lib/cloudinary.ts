import { v2 as cloudinary } from "cloudinary";
import { env } from "../config/env.js";

let configured = false;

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

const ALLOWED_IMAGE_DATA_URI =
  /^data:image\/(png|jpeg|webp|svg\+xml);base64,[A-Za-z0-9+/=\s]+$/;

export function isValidImageDataUri(dataUri: string): boolean {
  return ALLOWED_IMAGE_DATA_URI.test(dataUri.trim());
}

export async function uploadQuestionFigure(
  dataUri: string,
  publicName?: string
): Promise<{ url: string; publicId: string; width?: number; height?: number }> {
  if (!isCloudinaryConfigured()) {
    throw new Error("Cloudinary não está configurado neste ambiente.");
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
  const isSvg = dataUri.trim().startsWith("data:image/svg+xml");

  const result = await cloudinary.uploader.upload(dataUri, {
    folder: env.cloudinaryFolder || "preparolimpia/questions",
    public_id: `${safeSlug || "figura"}-${uniqueSuffix}`,
    resource_type: "image",
    overwrite: false,
    ...(isSvg ? {} : { transformation: [{ quality: "auto", fetch_format: "auto" }] }),
  });

  return {
    url: result.secure_url,
    publicId: result.public_id,
    width: result.width,
    height: result.height,
  };
}
