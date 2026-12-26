import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]   # raiz do projeto

# Carrega o .env pelo caminho absoluto
load_dotenv(BASE_DIR / ".env")

# "a,b" -> ["a", "b"]
SCOPES = [s.strip() for s in os.getenv("SCOPES", "").split(",") if s.strip()]

# Credenciais (pasta ignorada pelo Git)
JSON_DIR = BASE_DIR / "autenticacoes"
CREDENCIAIS_PATH = JSON_DIR / "credencial_google_drive.json"
TOKEN_PATH = JSON_DIR / "token.json"

MIME_SHEETS = "application/vnd.google-apps.spreadsheet"
MIME_XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"