
from datetime import datetime

from .config import DIRETORIO_LOGS, ARQUIVO_LOG


class EventLogger:
    def __init__(self):
        DIRETORIO_LOGS.mkdir(parents=True, exist_ok=True)

        if not ARQUIVO_LOG.exists():
            self.iniciar_arquivo()

    def iniciar_arquivo(self):
        data_sessao = datetime.now().strftime("%Y-%m-%d")

        with ARQUIVO_LOG.open("w", encoding="utf-8") as arquivo:
            arquivo.write("THREATLAB KEYLOGGER\n")
            arquivo.write(f"Session: {data_sessao}\n")
            arquivo.write("=" * 60 + "\n\n")

    def registrar_evento(self, origem, tecla):
        horario = datetime.now().strftime("%H:%M:%S")

        registro = (
            f"[{horario}] "
            f"SOURCE: {origem.upper()} | "
            f"KEY: {tecla}\n"
        )

        with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
            arquivo.write(registro)
