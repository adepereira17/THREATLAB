
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from keylogger.src.event_logger import EventLogger


class TestEventLogger(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.pasta_logs = Path(self.temp_dir.name)
        self.arquivo_log = self.pasta_logs / "log.txt"

        self.patcher_diretorio = patch(
            "keylogger.src.event_logger.DIRETORIO_LOGS",
            self.pasta_logs
        )

        self.patcher_arquivo = patch(
            "keylogger.src.event_logger.ARQUIVO_LOG",
            self.arquivo_log
        )

        self.patcher_diretorio.start()
        self.patcher_arquivo.start()

    def tearDown(self):
        self.patcher_diretorio.stop()
        self.patcher_arquivo.stop()
        self.temp_dir.cleanup()

    def test_criar_arquivo_de_log(self):
        EventLogger()

        self.assertTrue(self.arquivo_log.exists())

        conteudo = self.arquivo_log.read_text(
            encoding="utf-8"
        )

        self.assertIn("THREATLAB KEYLOGGER", conteudo)
        self.assertIn("Session:", conteudo)

    def test_criar_diretorio_automaticamente(self):
        self.pasta_logs.rmdir()

        EventLogger()

        self.assertTrue(self.pasta_logs.exists())
        self.assertTrue(self.arquivo_log.exists())

    def test_registrar_evento(self):
        logger = EventLogger()

        logger.registrar_evento(
            "SNAKE_GAME",
            "UP"
        )

        conteudo = self.arquivo_log.read_text(
            encoding="utf-8"
        )

        self.assertIn("SOURCE: SNAKE_GAME", conteudo)
        self.assertIn("KEY: UP", conteudo)

    def test_preservar_registros_existentes(self):
        self.arquivo_log.write_text(
            "REGISTRO ANTERIOR\n",
            encoding="utf-8"
        )

        logger = EventLogger()
        logger.registrar_evento(
            "TEXT_SIMULATOR",
            "A"
        )

        conteudo = self.arquivo_log.read_text(
            encoding="utf-8"
        )

        self.assertIn("REGISTRO ANTERIOR", conteudo)
        self.assertIn("SOURCE: TEXT_SIMULATOR", conteudo)
        self.assertIn("KEY: A", conteudo)

    def test_registrar_multiplos_eventos(self):
        logger = EventLogger()

        logger.registrar_evento("SNAKE_GAME", "UP")
        logger.registrar_evento("SNAKE_GAME", "LEFT")
        logger.registrar_evento("TEXT_SIMULATOR", "A")

        conteudo = self.arquivo_log.read_text(
            encoding="utf-8"
        )

        self.assertIn("KEY: UP", conteudo)
        self.assertIn("KEY: LEFT", conteudo)
        self.assertIn("KEY: A", conteudo)

        self.assertEqual(
            conteudo.count("SOURCE:"),
            3
        )


if __name__ == "__main__":
    unittest.main()
