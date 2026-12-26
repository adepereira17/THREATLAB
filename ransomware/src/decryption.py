from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

from .config import(DIRETORIO_CRIPTOGRAFADOS, DIRETORIO_RECUPERADOS)

def descriptografar_copia(arquivo_criptografado: Path, chave: bytes) -> Path:
    origem = arquivo_criptografado.resolve()
    diretorio_permitido = DIRETORIO_CRIPTOGRAFADOS.resolve()

    if not origem.is_relative_to(diretorio_permitido):
        raise ValueError("Arquivo fora da pasta permitida.")

    if not origem.is_file():
        raise FileNotFoundError("Arquivo não encontrado.")
    
    if not origem.name.endswith(".encrypted"):
        raise ValueError("Formato de arquivo inválido.")
    
    nome_original = origem.name.removesuffix(".encrypted")
    destino = DIRETORIO_RECUPERADOS / nome_original

    if destino.exists():
        raise FileExistsError("Arquivo recuperado já existe.")

    dados = origem.read_bytes()

    try:
        dados_recuperados = Fernet(chave).decrypt(dados)
    except InvalidToken as erro:
        raise ValueError("Chave incorreta ou arquivo inválido.") from erro
    
    DIRETORIO_RECUPERADOS.mkdir(parents=True, exist_ok=True)

    with destino.open("xb") as arquivo:
        arquivo.write(dados_recuperados)

    return destino