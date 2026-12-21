import os
from pathlib import Path
from dotenv import load_dotenv

BASE_ENV = Path(__file__).resolve().parents[2]

# Carrega o .env pelo caminho absoluto, independente de onde o script é executado
load_dotenv(BASE_ENV / ".env")

SCOPES = os.getenv("SCOPES")

# 📌 Caminho da pasta atual (conectores)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 📌 Subpasta onde estão os JSONs
JSON_DIR = os.path.join(BASE_DIR, "arquivos_json")

# 📌 Caminhos completos
TOKEN_PATH = os.path.join(JSON_DIR, "token.json")
CREDENCIAIS_PATH = os.path.join(JSON_DIR, "google_credenciais.json")

# 📌 Caminho da pasta atual (autenticacoes)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 📌 Subpasta onde estão os JSONs
JSON_DIR = os.path.join(BASE_DIR, "arquivos_json")

# 📌 Caminhos completos
TOKEN_PATH = os.path.join(JSON_DIR, "token.json")
CREDENCIAIS_PATH = os.path.join(JSON_DIR, "google_credenciais.json")