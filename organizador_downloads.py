import os
import shutil
from pathlib import Path

MAPA_EXTENSOES = {
    (".pdf",): "PDFs",
    (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg"): "Imagens",
    (".exe", ".msi", ".apk", ".dmg"): "Instaladores",
    (".doc", ".docx", ".txt", ".rtf", ".odt"): "Documentos",
    (".xls", ".xlsx", ".csv"): "Planilhas",
    (".ppt", ".pptx"): "Apresentacoes",
    (".zip", ".rar", ".7z", ".tar", ".gz"): "Compactados",
    (".mp3", ".wav", ".flac", ".m4a",): "Audios",
    (".mp4", ".mkv", ".avi", ".mov", ".webm"): "Videos",
    (".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yaml", ".yml"): "Codigo",

}

PASTA_DOWNLOADS = Path.home() / "Downloads"

for pasta_nome in MAPA_EXTENSOES.values():
    pasta_destino = PASTA_DOWNLOADS / pasta_nome
    pasta_destino.mkdir(exist_ok=True)


def obter_pasta_destino(arquivo: Path) -> Path:
    """
    Recebe um arquivo (Path) e retorna a pasta de destinho (Path).
    Se a extensão não estiver no mapa, retornar a pasta 'Outros'.
    """
    extensao = arquivo.suffix.lower()

    for extensoes, pasta_nome in MAPA_EXTENSOES.items():
        if extensao in extensoes:
            return PASTA_DOWNLOADS / pasta_nome
    
    return PASTA_DOWNLOADS / "Outros"

def organizar():
    print(f"Varrendo: {PASTA_DOWNLOADS}")
    
    pastas_protegidas = set(MAPA_EXTENSOES.values()) | {"Outros"}

    contador = {"movidos": 0, "erros": 0, "ignorados": 0}

    for item in PASTA_DOWNLOADS.iterdir():
        if item.is_dir():
            if item.name in pastas_protegidas:
                contador["ignorados"] += 1
                continue
            else:
                contador["ignorados"] += 1
                continue
        
        if item.name.startswith(".") or item.name.startswith("~"):
            contador["ignorados"] += 1
            continue

        pasta_destino = obter_pasta_destino(item)

        if item.parent == pasta_destino:
            contador["ignorados"] += 1
            continue

        try:
            destino_final = pasta_destino / item.name

            contador_sufixo = 1
            while destino_final.exists():
                stem = item.stem
                sufixo = item.suffix
                novo_nome = f"{stem}_{contador_sufixo}{sufixo}"
                destino_final = pasta_destino / novo_nome
                contador_sufixo += 1
            
            shutil.move(str(item), str(destino_final))
            print(f"{item.name} -> {pasta_destino.name}/")
            contador["movidos"] += 1
        
        except PermissionError:
            print(f"{item.name} -> Arquivo em uso ou sem permissão.")
            contador["erros"] += 1
        except Exception as e:
            print(f"{item.name} - Error {e}")
            contador["erros"] += 1

    print(f"\n Resumo: {contador['movidos']} movidos, {contador['ignorados']} ignorados, {contador['erros']} erros.")

if __name__ == "__main__":
    organizar()
