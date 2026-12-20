import mongoose from "mongoose";
import { env } from "./env.js";

interface MongooseCache {
  conn: typeof mongoose | null;
  promise: Promise<typeof mongoose> | null;
}

const globalForMongoose = globalThis as typeof globalThis & {
  __preparolimpiaMongooseCache?: MongooseCache;
};

const cached: MongooseCache =
  globalForMongoose.__preparolimpiaMongooseCache || {
    conn: null,
    promise: null,
  };

globalForMongoose.__preparolimpiaMongooseCache = cached;

export function isDatabaseConnected(): boolean {
  return mongoose.connection.readyState === 1;
}

export async function connectDatabase(): Promise<boolean> {
  if (isDatabaseConnected()) {
    return true;
  }

  if (!env.mongodbUri) {
    if (!env.isVercel) {
      console.warn(
        "[MongoDB] MONGODB_URI não definido. A API iniciará sem banco (rotas públicas de catálogo funcionam; login e questões exigem MongoDB)."
      );
    }
    return false;
  }

  if (!cached.promise) {
    cached.promise = mongoose.connect(env.mongodbUri, {
      serverSelectionTimeoutMS: 5000,
      bufferCommands: false,
    });
  }

  try {
    cached.conn = await cached.promise;
    if (!env.isVercel) {
      console.log("[MongoDB] Conectado com sucesso.");
    }
    return true;
  } catch (error) {
    cached.promise = null;
    cached.conn = null;
    const message = error instanceof Error ? error.message : "Erro desconhecido";
    console.warn(`[MongoDB] Falha ao conectar: ${message}`);
    return false;
  }
}
