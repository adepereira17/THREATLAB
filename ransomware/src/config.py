from pathlib import Path
# Diretório principal do módulo Ransomware
BASE_DIR = Path(__file__).resolve().parents[1]

# Diretórios do laboratório
DIRETORIO_ORIGINAIS = (BASE_DIR / "laboratorio" / "arquivos_originais")
DIRETORIO_CRIPTOGRAFADOS = (BASE_DIR / "laboratorio" / "arquivos_criptografados")
DIRETORIO_RECUPERADOS = (BASE_DIR / "laboratorio" / "arquivos_recuperados")

# Armazenamento local da chave
DIRETORIO_CHAVES = BASE_DIR / "laboratorio" / "chaves"
ARQUIVO_CHAVE = DIRETORIO_CHAVES / "chave.key"