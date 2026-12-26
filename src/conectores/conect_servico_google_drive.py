from googleapiclient.discovery import build

from src.conectores.conect_google_drive import buscar_credenciais

def criar_servico():
    return build("drive", "v3", credentials=buscar_credenciais())

def listar_arquivos(servico):
    resultados = (
        servico.files().list(pageSize=10, fields="files(id, name, mimeType)").execute()
    )
    return resultados.get("files", [])


def buscar_pasta_id(servico, nome: str, pasta_id: str | None = None):
    query = f"name='{nome}' and trashed=false"
    if pasta_id:
        query += f" and '{pasta_id}' in parents"

    resultados = servico.files().list(q=query, fields="files(id)").execute()
    arquivos = resultados.get("files", [])

    if not arquivos:
        raise FileNotFoundError(f"Arquivo não encontrado no Drive: {nome}")
    return arquivos[0]["id"]