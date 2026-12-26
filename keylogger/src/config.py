from pathlib import Path 

# Diretório principal do módulo
BASE_DIR = Path(__file__).resolve().parents[1]

# Diretórios do laboratório
DIRETORIO_LOGS = BASE_DIR / "laboratorio" / "logs"

# Arquivo de registros da sessão
ARQUIVO_LOG = DIRETORIO_LOGS / "log.txt"

#Arquivo de relatório exportado
ARQUIVO_RELATORIO = DIRETORIO_LOGS / "relatorio.txt"