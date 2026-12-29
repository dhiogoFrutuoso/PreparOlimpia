import mongoose from "mongoose";
import { env } from "./env.js";

interface MongooseCache {
  conn: typeof mongoose | null;
  promise: Promise<typeof mongoose> | null;
  connecting: boolean;
  listenersRegistered: boolean;
}

const globalForMongoose = globalThis as typeof globalThis & {
  __preparolimpiaMongooseCache?: MongooseCache;
};

const cached: MongooseCache =
  globalForMongoose.__preparolimpiaMongooseCache || {
    conn: null,
    promise: null,
    connecting: false,
    listenersRegistered: false,
  };

globalForMongoose.__preparolimpiaMongooseCache = cached;

function ensureConnectionListeners(): void {
  if (cached.listenersRegistered) return;
  cached.listenersRegistered = true;

  mongoose.connection.on("disconnected", () => {
    cached.conn = null;
    if (!cached.connecting) {
      cached.promise = null;
    }
  });

  mongoose.connection.on("error", () => {
    if (mongoose.connection.readyState !== 1) {
      cached.conn = null;
      if (!cached.connecting) {
        cached.promise = null;
      }
    }
  });
}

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

  ensureConnectionListeners();

  // Se a conexão caiu em ambiente Serverless, descarta qualquer promise antiga antes de reconectar.
  if (cached.promise && !cached.connecting) {
    cached.promise = null;
    cached.conn = null;
  }

  if (!cached.promise) {
    cached.connecting = true;
    const connectPromise = mongoose.connect(env.mongodbUri, {
      serverSelectionTimeoutMS: 5000,
      bufferCommands: false,
    });
    cached.promise = connectPromise;
    connectPromise.finally(() => {
      if (cached.promise === connectPromise) {
        cached.promise = null;
      }
      cached.connecting = false;
    });
  }

  try {
    const conn = await cached.promise;
    if (!isDatabaseConnected()) {
      cached.conn = null;
      cached.promise = null;
      return false;
    }
    cached.conn = conn;
    if (!env.isVercel) {
      console.log("[MongoDB] Conectado com sucesso.");
    }
    return true;
  } catch (error) {
    cached.promise = null;
    cached.conn = null;
    cached.connecting = false;
    const message = error instanceof Error ? error.message : "Erro desconhecido";
    console.warn(`[MongoDB] Falha ao conectar: ${message}`);
    return false;
  }
}
