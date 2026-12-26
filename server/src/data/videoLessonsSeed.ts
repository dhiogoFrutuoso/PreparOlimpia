import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const seedPath = path.join(__dirname, "seeds", "videoLessons.json");

export interface VideoLessonSeedItem {
  title: string;
  description: string;
  url: string;
  platform: "portal-obmep" | "youtube" | "khan-academy" | "outro";
  author: string;
  authorUrl?: string;
  area: "matematica" | "astronomia" | "astronautica";
  topic: string;
  olympiads: string[];
  difficulty: "facil" | "medio" | "dificil";
  format: "aula" | "curso";
  durationMinutes: number;
  language?: string;
  published: boolean;
}

export const VIDEO_LESSONS_SEED: VideoLessonSeedItem[] = JSON.parse(
  fs.readFileSync(seedPath, "utf-8")
) as VideoLessonSeedItem[];
