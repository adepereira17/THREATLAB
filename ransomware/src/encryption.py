from pathlib import Path 
from cryptography.fernet import Fernet

from .config import (DIRETORIO_ORIGINAIS, DIRETORIO_CRIPTOGRAFADOS)

def gerar_chave(caminho_chave: Path) -> bytes:
    caminho_chave.parent.mkdir(parents=True, exist_ok=True)

    if caminho_chave.exists():
        raise FileExistsError(
            "Já existe uma chave. Não será sobrescrita."
        )
    
    chave = Fernet.generate_key()

    with caminho_chave.open("xb") as arquivo:
        arquivo.write(chave)
    
    return chave

def criptografar_copia(arquivo_origem: Path, chave: bytes) -> Path:
    origem = arquivo_origem.resolve()
    diretorio_permitido = DIRETORIO_ORIGINAIS.resolve()

    if not origem.is_relative_to(diretorio_permitido):
        raise ValueError("Arquivo fora da pasta de originais.")
    
    if not origem.is_file():
        raise FileNotFoundError("Arquivo não encontrado.")
    
    DIRETORIO_CRIPTOGRAFADOS.mkdir(parents=True, exist_ok=True)

    destino = DIRETORIO_CRIPTOGRAFADOS / (origem.name + ".encrypted")

    if destino.exists():
        raise FileExistsError("Arquivo já criptografado.")
    
    dados = origem.read_bytes()
    resultado = Fernet(chave).encrypt(dados)

    with destino.open("xb") as arquivo:
        arquivo.write(resultado)
    
    return destino