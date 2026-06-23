🗂️ Organizador de Downloads - Python
Script Python que organiza automaticamente os arquivos da pasta Downloads em subpastas por tipo.

✨ Funcionalidades
✅ Move arquivos por extensão (PDF, Imagens, Vídeos, etc.)
✅ Cria pastas de destino automaticamente
✅ Evita sobrescrever arquivos (renomeia com _1, _2...)
✅ Ignora pastas e arquivos ocultos
✅ Trata erros de permissão e arquivos em uso
📁 Estrutura gerada
Downloads/ ├── PDFs/ ├── Imagens/ ├── Instaladores/ ├── Documentos/ ├── Planilhas/ ├── Apresentacoes/ ├── Compactados/ ├── Audios/ ├── Videos/ ├── Codigo/ └── Outros/

🚀 Como usar
1. Clone o repositório
Code
· bash
git clone https://github.com/SEU_USUARIO/organizador-downloads-python.git
cd organizador-downloads-python

### 2. Execute
```bash
python organizador_downloads.py
3. Exemplo de saída
Code
Varrendo: C:\Users\henri\Downloads
  ✅ foto.jpg → Imagens/
  ✅ documento.pdf → PDFs/
  ✅ planilha.xlsx → Planilhas/

📊 Resumo: 3 movidos, 5 ignorados, 0 erros
🛠️ Tecnologias
Python 3.11+
pathlib — manipulação de caminhos
shutil — mover arquivos
os — operações do sistema
📝 Licença
MIT — use à vontade!