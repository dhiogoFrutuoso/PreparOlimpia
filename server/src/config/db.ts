import mongoose from "mongoose";
import { env } from "./env.js";

export async function connectDatabase(): Promise<boolean> {
  if (!env.mongodbUri) {
    console.warn(
      "[MongoDB] MONGODB_URI não definido. A API iniciará sem banco (rotas públicas de catálogo funcionam; login e questões exigem MongoDB)."
    );
    return false;
  }

  try {
    await mongoose.connect(env.mongodbUri, {
      serverSelectionTimeoutMS: 5000,
    });
    console.log("[MongoDB] Conectado com sucesso.");
    return true;
  } catch (error) {
    const message = error instanceof Error ? error.message : "Erro desconhecido";
    console.warn(`[MongoDB] Falha ao conectar: ${message}`);
    return false;
  }
}

export function isDatabaseConnected(): boolean {
  return mongoose.connection.readyState === 1;
}
