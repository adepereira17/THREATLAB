
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from keylogger.src.log_viewer import LogViewer


class TestLogViewer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.arquivo_log = Path(self.temp_dir.name) / "log.txt"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_arquivo_de_log_inexistente(self):
        with patch(
            "keylogger.src.log_viewer.ARQUIVO_LOG",
            self.arquivo_log
        ):
            self.assertFalse(self.arquivo_log.exists())

    def test_arquivo_de_log_existente(self):
        self.arquivo_log.write_text(
            "THREATLAB KEYLOGGER\n"
            "Session: 2026-12-26\n"
            "[14:10:01] SOURCE: SNAKE_GAME | KEY: UP\n",
            encoding="utf-8"
        )

        with patch(
            "keylogger.src.log_viewer.ARQUIVO_LOG",
            self.arquivo_log
        ):
            self.assertTrue(self.arquivo_log.exists())

            conteudo = self.arquivo_log.read_text(
                encoding="utf-8"
            )

            self.assertIn("THREATLAB KEYLOGGER", conteudo)
            self.assertIn("SOURCE: SNAKE_GAME", conteudo)


if __name__ == "__main__":
    unittest.main()
