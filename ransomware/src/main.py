import sys
from pathlib import Path

from .interface import InterfaceRansomware

def main():

    if len(sys.argv) < 2:
        print(
            "Uso: python -m ransomware.src.main "
            "<arquivo.encrypted>"
        )
        return

    arquivo = Path(sys.argv[1]).resolve()

    if not arquivo.is_file():
        print(f"Arquivo não encontrado: {arquivo}")
        return

    if not arquivo.name.endswith(".encrypted"):
        print("O arquivo selecionado não possui extensão .encrypted")
        return

    interface = InterfaceRansomware(arquivo)
    interface.executar()

if __name__ == "__main__":
    main()