from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

import os

from src.config.config import CREDENCIAIS_PATH, JSON_DIR, SCOPES, TOKEN_PATH
from src.utils.utils_log import get_logger

log = get_logger(__name__)

def buscar_credenciais():
    creds = None

    try:
        # 🔹 Carrega token salvo
        if os.path.exists(TOKEN_PATH):
            creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

        # 🔹 Se não existir ou estiver inválido
        if not creds or not creds.valid:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENCIAIS_PATH, SCOPES)
            creds = flow.run_local_server(port=0)

            # 🔹 Garante que a pasta existe
            os.makedirs(JSON_DIR, exist_ok=True)

            # 🔹 Salva o token
            with open(TOKEN_PATH, "w") as token:
                token.write(creds.to_json())
                log.info("\n✅Token salvo com sucesso")

            log.info("\n✅Google Drive autenticado com sucesso")
        return creds

    except Exception as e:
        log.error(f"\n❌Erro em autenticacoes no google_drive.py: {e}")
        raise