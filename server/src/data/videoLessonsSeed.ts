import videoLessonsRaw from "./seeds/videoLessons.json" with { type: "json" };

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

export const VIDEO_LESSONS_SEED: VideoLessonSeedItem[] =
  videoLessonsRaw as VideoLessonSeedItem[];
