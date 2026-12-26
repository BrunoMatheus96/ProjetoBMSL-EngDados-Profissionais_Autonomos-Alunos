import io

import pandas as pd

from src.config.config import MIME_SHEETS, MIME_XLSX


def ler_planilha(servico, file_id, nome_aba=0):
    arquivo = servico.files().get(fileId=file_id, fields="mimeType").execute()

    if arquivo["mimeType"] == MIME_SHEETS:
        request = servico.files().export_media(fileId=file_id, mimeType=MIME_XLSX)
    else:
        request = servico.files().get_media(fileId=file_id)

    conteudo = io.BytesIO(request.execute())
    return pd.read_excel(conteudo, sheet_name=nome_aba, engine="openpyxl")
