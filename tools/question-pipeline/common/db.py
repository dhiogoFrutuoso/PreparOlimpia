"""Conexão segura com o MongoDB lendo server/.env (sem expor credenciais em logs)."""

from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.database import Database

REPO_ROOT = Path(__file__).resolve().parents[3]
SERVER_ENV_PATH = REPO_ROOT / "server" / ".env"


def get_mongo_client() -> MongoClient:
    if SERVER_ENV_PATH.exists():
        load_dotenv(SERVER_ENV_PATH, override=False)
    uri = os.environ.get("MONGODB_URI", "").strip()
    if not uri:
        raise RuntimeError("MONGODB_URI não encontrado em server/.env ou ambiente.")
    return MongoClient(uri, serverSelectionTimeoutMS=10000)


def get_database(client: MongoClient) -> Database:
    db = client.get_default_database(default="test")
    return db
