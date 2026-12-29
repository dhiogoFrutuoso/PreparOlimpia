import {
  rateLimit,
  type ClientRateLimitInfo,
  type IncrementResponse,
  type Options,
  type Store,
} from "express-rate-limit";
import mongoose from "mongoose";
import { connectDatabase, isDatabaseConnected } from "../config/db.js";
import { env } from "../config/env.js";
import { RateLimitEntry } from "../models/RateLimitEntry.js";

const FIFTEEN_MINUTES_MS = 15 * 60 * 1000;
const MAX_FALLBACK_KEYS = 2000;

interface FallbackEntry {
  totalHits: number;
  resetTime: Date;
}

export class MongoRateLimitStore implements Store {
  public readonly prefix: string;
  public readonly localKeys = false;
  private windowMs: number;
  private readonly fallback = new Map<string, FallbackEntry>();

  constructor(prefix: string, windowMs = FIFTEEN_MINUTES_MS) {
    this.prefix = prefix;
    this.windowMs = windowMs;
  }

  init(options: Options): void {
    this.windowMs = options.windowMs;
  }

  private buildKey(key: string): string {
    return `${this.prefix}${key}`;
  }

  private async canUseMongo(): Promise<boolean> {
    if (!isDatabaseConnected() && env.mongodbUri) {
      await connectDatabase();
    }
    return isDatabaseConnected() && Boolean(mongoose.connection.db);
  }

  private pruneFallback(nowMs: number): void {
    if (this.fallback.size < MAX_FALLBACK_KEYS) return;
    for (const [k, entry] of this.fallback) {
      if (entry.resetTime.getTime() <= nowMs) {
        this.fallback.delete(k);
      }
    }
    if (this.fallback.size >= MAX_FALLBACK_KEYS) {
      const oldestKey = this.fallback.keys().next().value;
      if (oldestKey) this.fallback.delete(oldestKey);
    }
  }

  private incrementFallback(storageKey: string, now: Date, nextReset: Date): IncrementResponse {
    const nowMs = now.getTime();
    const existing = this.fallback.get(storageKey);
    if (!existing || existing.resetTime.getTime() <= nowMs) {
      this.pruneFallback(nowMs);
      const fresh = { totalHits: 1, resetTime: nextReset };
      this.fallback.set(storageKey, fresh);
      return fresh;
    }

    existing.totalHits += 1;
    return {
      totalHits: existing.totalHits,
      resetTime: existing.resetTime,
    };
  }

  private async atomicMongoIncrement(
    storageKey: string,
    now: Date,
    nextReset: Date
  ): Promise<IncrementResponse> {
    const pipeline = [
      {
        $set: {
          key: storageKey,
          totalHits: {
            $cond: [
              {
                $or: [
                  { $eq: [{ $ifNull: ["$resetTime", null] }, null] },
                  { $lte: ["$resetTime", now] },
                ],
              },
              1,
              { $add: [{ $ifNull: ["$totalHits", 0] }, 1] },
            ],
          },
          resetTime: {
            $cond: [
              {
                $or: [
                  { $eq: [{ $ifNull: ["$resetTime", null] }, null] },
                  { $lte: ["$resetTime", now] },
                ],
              },
              nextReset,
              "$resetTime",
            ],
          },
        },
      },
    ];

    const runUpdate = () =>
      RateLimitEntry.findOneAndUpdate({ key: storageKey }, pipeline, {
        upsert: true,
        new: true,
        updatePipeline: true,
      }).lean();

    try {
      const doc = await runUpdate();
      if (doc && typeof doc.totalHits === "number" && doc.resetTime) {
        return {
          totalHits: doc.totalHits,
          resetTime: new Date(doc.resetTime),
        };
      }
      return { totalHits: 1, resetTime: nextReset };
    } catch (error) {
      // Em corrida de primeiro upsert simultâneo (E11000), tenta novamente uma vez.
      if (
        error instanceof Error &&
        "code" in error &&
        (error as { code?: number }).code === 11000
      ) {
        const doc = await runUpdate();
        if (doc && typeof doc.totalHits === "number" && doc.resetTime) {
          return {
            totalHits: doc.totalHits,
            resetTime: new Date(doc.resetTime),
          };
        }
      }
      throw error;
    }
  }

  async get(key: string): Promise<ClientRateLimitInfo | undefined> {
    const storageKey = this.buildKey(key);
    const now = new Date();

    if (await this.canUseMongo()) {
      try {
        const doc = await RateLimitEntry.findOne({ key: storageKey }).lean();
        if (!doc || !doc.resetTime || new Date(doc.resetTime).getTime() <= now.getTime()) {
          return undefined;
        }
        return {
          totalHits: doc.totalHits,
          resetTime: new Date(doc.resetTime),
        };
      } catch {
        // Fallback local se houver falha transitória no MongoDB.
      }
    }

    const existing = this.fallback.get(storageKey);
    if (!existing || existing.resetTime.getTime() <= now.getTime()) {
      this.fallback.delete(storageKey);
      return undefined;
    }
    return {
      totalHits: existing.totalHits,
      resetTime: existing.resetTime,
    };
  }

  async increment(key: string): Promise<IncrementResponse> {
    const storageKey = this.buildKey(key);
    const now = new Date();
    const nextReset = new Date(now.getTime() + this.windowMs);

    if (await this.canUseMongo()) {
      try {
        return await this.atomicMongoIncrement(storageKey, now, nextReset);
      } catch {
        // Fallback seguro para não derrubar requisições legítimas em erro transitório do banco.
      }
    }

    return this.incrementFallback(storageKey, now, nextReset);
  }

  async decrement(key: string): Promise<void> {
    const storageKey = this.buildKey(key);
    if (await this.canUseMongo()) {
      try {
        await RateLimitEntry.updateOne(
          { key: storageKey, totalHits: { $gt: 0 } },
          { $inc: { totalHits: -1 } }
        );
        return;
      } catch {
        // Fallback abaixo.
      }
    }

    const existing = this.fallback.get(storageKey);
    if (existing && existing.totalHits > 0) {
      existing.totalHits -= 1;
    }
  }

  async resetKey(key: string): Promise<void> {
    const storageKey = this.buildKey(key);
    this.fallback.delete(storageKey);
    if (await this.canUseMongo()) {
      try {
        await RateLimitEntry.deleteOne({ key: storageKey });
      } catch {
        // Ignora erro transitório ao limpar chave.
      }
    }
  }
}

export function createDistributedRateLimitStore(
  prefix: string,
  windowMs = FIFTEEN_MINUTES_MS
): MongoRateLimitStore {
  return new MongoRateLimitStore(prefix, windowMs);
}

export const authGeneralLimiter = rateLimit({
  windowMs: FIFTEEN_MINUTES_MS,
  limit: 60,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  store: createDistributedRateLimitStore("rl:auth-general:", FIFTEEN_MINUTES_MS),
  message: {
    error: "Muitas requisições em sequência. Aguarde alguns minutos e tente novamente.",
  },
});

export const authStrictLimiter = rateLimit({
  windowMs: FIFTEEN_MINUTES_MS,
  limit: 10,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  store: createDistributedRateLimitStore("rl:auth-strict:", FIFTEEN_MINUTES_MS),
  message: {
    error: "Muitas tentativas de autenticação. Aguarde 15 minutos antes de tentar novamente.",
  },
});

export const contactLimiter = rateLimit({
  windowMs: FIFTEEN_MINUTES_MS,
  limit: 5,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  store: createDistributedRateLimitStore("rl:contact:", FIFTEEN_MINUTES_MS),
  message: {
    error: "Limite de envios atingido. Aguarde alguns minutos antes de enviar outra mensagem.",
  },
});

export const apiWriteLimiter = rateLimit({
  windowMs: FIFTEEN_MINUTES_MS,
  limit: 60,
  standardHeaders: "draft-8",
  legacyHeaders: false,
  store: createDistributedRateLimitStore("rl:api-write:", FIFTEEN_MINUTES_MS),
  message: {
    error: "Muitas alterações em sequência. Aguarde alguns minutos e tente novamente.",
  },
});
