import mongoose from "mongoose";
import { connectDatabase } from "../config/db.js";
import { AUTHOR_QUESTIONS_SEED } from "../data/authorQuestionsSeed.js";
import { EXAM_QUESTION_TAGS_SEED, PAST_EXAMS_SEED } from "../data/pastExamsSeed.js";
import { ExamQuestionTag } from "../models/ExamQuestionTag.js";
import { PastExam } from "../models/PastExam.js";
import { Question } from "../models/Question.js";
import { User } from "../models/User.js";

// ID determinístico usado apenas caso o seed rode antes de existir qualquer usuário admin.
const FALLBACK_SEED_CREATOR_ID = new mongoose.Types.ObjectId("000000000000000000000001");

async function runSeed() {
  const connected = await connectDatabase();
  if (!connected) {
    console.error("[Seed] Configure MONGODB_URI em server/.env antes de rodar o seed.");
    process.exit(1);
  }

  const examOps = PAST_EXAMS_SEED.map((exam) => ({
    updateOne: {
      filter: {
        olympiad: exam.olympiad,
        year: exam.year,
        phase: exam.phase,
        level: exam.level,
        variant: exam.variant,
      },
      update: { $set: { ...exam, published: true } },
      upsert: true,
    },
  }));

  if (examOps.length > 0) {
    await PastExam.bulkWrite(examOps, { ordered: false });
  }

  const allExams = await PastExam.find(
    {},
    { _id: 1, olympiad: 1, year: 1, phase: 1, level: 1, variant: 1 }
  ).lean();
  const examIdMap = new Map<string, mongoose.Types.ObjectId>();
  for (const doc of allExams) {
    const key = `${doc.olympiad}|${doc.year}|${doc.phase}|${doc.level}|${doc.variant || ""}`;
    examIdMap.set(key, doc._id);
    const baseKey = `${doc.olympiad}|${doc.year}|${doc.phase}|${doc.level}|`;
    if (!examIdMap.has(baseKey)) {
      examIdMap.set(baseKey, doc._id);
    }
  }

  const tagOps = EXAM_QUESTION_TAGS_SEED.map((item) => {
    const { variant = "", area = "matematica", ...rest } = item;
    const examKey = `${item.olympiad}|${item.year}|${item.phase}|${item.level}|${variant}`;
    const fallbackKey = `${item.olympiad}|${item.year}|${item.phase}|${item.level}|`;
    const pastExamId = examIdMap.get(examKey) || examIdMap.get(fallbackKey) || null;

    return {
      updateOne: {
        filter: {
          olympiad: item.olympiad,
          year: item.year,
          phase: item.phase,
          level: item.level,
          questionNumber: item.questionNumber,
        },
        update: { $set: { ...rest, area, pastExamId, published: true } },
        upsert: true,
      },
    };
  });

  if (tagOps.length > 0) {
    await ExamQuestionTag.bulkWrite(tagOps, { ordered: false });
  }

  // Questões autorais (idempotente: não sobrescreve edições feitas pelo admin em deletedAt/published)
  const adminUser =
    (await User.findOne({ role: "admin" }).select("_id").lean()) ||
    (await User.findOne({}).select("_id").lean());
  const creatorId = adminUser?._id ?? FALLBACK_SEED_CREATOR_ID;

  const authorOps = AUTHOR_QUESTIONS_SEED.map((q) => ({
    updateOne: {
      filter: {
        title: q.title,
        olympiad: q.olympiad,
        level: q.level,
        topic: q.topic,
      },
      update: {
        $set: {
          statement: q.statement,
          difficulty: q.difficulty,
          type: q.type,
          options: q.options,
          correctOption: q.correctOption ?? "",
          hint: q.hint ?? "",
          authorSolution: q.authorSolution ?? "",
          figure: q.figure ?? null,
          isOriginal: q.isOriginal,
          sourceNote: q.sourceNote,
        },
        $setOnInsert: {
          published: q.published,
          deletedAt: null,
          createdBy: creatorId,
        },
      },
      upsert: true,
    },
  }));

  if (authorOps.length > 0) {
    await Question.bulkWrite(authorOps, { ordered: false });
  }

  console.log(
    `[Seed] Concluído: ${examOps.length} provas antigas, ${tagOps.length} questões mapeadas e ${authorOps.length} questões autorais sincronizadas.`
  );
  await mongoose.disconnect();
}

runSeed().catch(async (error) => {
  console.error("[Seed] Erro:", error);
  await mongoose.disconnect();
  process.exit(1);
});
