import { Router } from "express";
import { OLYMPIADS } from "../data/olympiads.js";

export const olympiadsRouter = Router();

olympiadsRouter.get("/", (_req, res) => {
  res.json({ items: OLYMPIADS });
});

olympiadsRouter.get("/:slug", (req, res) => {
  const olympiad = OLYMPIADS.find((item) => item.slug === req.params.slug);
  if (!olympiad) {
    res.status(404).json({ error: "Olimpíada não encontrada." });
    return;
  }
  res.json(olympiad);
});
