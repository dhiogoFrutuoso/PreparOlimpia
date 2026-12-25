import mongoose from "mongoose";
import { connectDatabase } from "../config/db.js";
import { EXAM_QUESTION_TAGS_SEED, PAST_EXAMS_SEED } from "../data/pastExamsSeed.js";
import { ExamQuestionTag } from "../models/ExamQuestionTag.js";
import { PastExam } from "../models/PastExam.js";

async function runSeed() {
  const connected = await connectDatabase();
  if (!connected) {
    console.error("[Seed] Configure MONGODB_URI em server/.env antes de rodar o seed.");
    process.exit(1);
  }

  let examUpserts = 0;
  const examIdMap = new Map<string, mongoose.Types.ObjectId>();

  for (const exam of PAST_EXAMS_SEED) {
    const filter = {
      olympiad: exam.olympiad,
      year: exam.year,
      phase: exam.phase,
      level: exam.level,
      variant: exam.variant,
    };

    const doc = await PastExam.findOneAndUpdate(
      filter,
      { $set: { ...exam, published: true } },
      { upsert: true, new: true }
    );

    const key = `${exam.olympiad}|${exam.year}|${exam.phase}|${exam.level}|${exam.variant}`;
    examIdMap.set(key, doc._id);
    // Also index without variant for fallback matching
    const baseKey = `${exam.olympiad}|${exam.year}|${exam.phase}|${exam.level}|`;
    if (!examIdMap.has(baseKey)) {
      examIdMap.set(baseKey, doc._id);
    }
    examUpserts += 1;
  }

  let tagUpserts = 0;
  for (const item of EXAM_QUESTION_TAGS_SEED) {
    const { variant = "", ...rest } = item;
    const examKey = `${item.olympiad}|${item.year}|${item.phase}|${item.level}|${variant}`;
    const fallbackKey = `${item.olympiad}|${item.year}|${item.phase}|${item.level}|`;
    const pastExamId = examIdMap.get(examKey) || examIdMap.get(fallbackKey) || null;

    await ExamQuestionTag.findOneAndUpdate(
      {
        olympiad: item.olympiad,
        year: item.year,
        phase: item.phase,
        level: item.level,
        questionNumber: item.questionNumber,
      },
      { $set: { ...rest, pastExamId, published: true } },
      { upsert: true, new: true }
    );
    tagUpserts += 1;
  }

  console.log(
    `[Seed] Concluído: ${examUpserts} provas antigas e ${tagUpserts} questões mapeadas sincronizadas.`
  );
  await mongoose.disconnect();
}

runSeed().catch(async (error) => {
  console.error("[Seed] Erro:", error);
  await mongoose.disconnect();
  process.exit(1);
});
