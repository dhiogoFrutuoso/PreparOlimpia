import { app } from "./app.js";
import { connectDatabase } from "./config/db.js";
import { env } from "./config/env.js";

async function start() {
  await connectDatabase();
  app.listen(env.port, () => {
    console.log(`[PreparOlímpia API] Rodando em http://localhost:${env.port}`);
  });
}

start();
