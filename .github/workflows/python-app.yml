from pathlib import Path
from organizador_downloads import obter_pasta_destino, MAPA_EXTENSOES

def test_obter_pasta_destino_pdf():
    arquivo = Path("teste.pdf")
    resultado = obter_pasta_destino(arquivo)
    assert resultado.name == "PDFs"

def test_obter_pasta_destino_jpg():
    arquivo = Path("foto.jpg")
    resultado = obter_pasta_destino(arquivo)
    assert resultado.name == "Imagens"

def test_obter_pasta_destino_desconhecido():
    arquivo = Path("arquivo.xyz")
    resultado = obter_pasta_destino(arquivo)
    assert resultado.name == "Outros"
