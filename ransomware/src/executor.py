from .config import(DIRETORIO_ORIGINAIS, DIRETORIO_CRIPTOGRAFADOS, ARQUIVO_CHAVE)
from .encryption import(gerar_chave, criptografar_copia)

def main():
    arquivos = [
        arquivo
        for arquivo in DIRETORIO_ORIGINAIS.iterdir()
        if arquivo.is_file()
    ]

    if not arquivos:
        print("Nenhum arquivo encontrado no laboratório.")
        return
    
    if ARQUIVO_CHAVE.exists():
        print("A chave de criptografia já existe.")
        print(f"Local: {ARQUIVO_CHAVE}")
        print("Não será criada uma nova chave.")
        return

    try:
        chave = gerar_chave(ARQUIVO_CHAVE)

        print("\nTHREATLAB - SIMULAÇÃO DE RANSOMWARE")
        print("-" * 45)

        for arquivo in arquivos:
            resultado = criptografar_copia(arquivo, chave)

            print(f"[OK] {arquivo.name}")
            print(f"     Gerado: {resultado.name}")

        print("\nCriptografia concluída.")
        print(f"Arquivos: {len(arquivos)}")
        print(f"Chave armazenada em: {ARQUIVO_CHAVE}")
    
    except Exception as erro:
        print(f"\nErro durante a execução: {erro}")

if __name__ == "__main__":
    main()