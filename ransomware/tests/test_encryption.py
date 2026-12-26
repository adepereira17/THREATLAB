
import hashlib
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

from cryptography.fernet import Fernet

from ransomware.src import encryption, decryption


class TestRansomware(unittest.TestCase):

    def setUp(self):
        self.ambiente = tempfile.TemporaryDirectory()
        self.addCleanup(self.ambiente.cleanup)
        self.base = Path(self.ambiente.name)

        self.originais = self.base / "originais"
        self.criptografados = self.base / "criptografados"
        self.recuperados = self.base / "recuperados"
        self.chaves = self.base / "chaves"

        self.originais.mkdir()

        self.arquivo_original = self.originais / "teste.txt"
        self.arquivo_original.write_text(
            "THREATLAB - Teste de integridade",
            encoding="utf-8"
        )

        self.chave = Fernet.generate_key()

        self.patches = [
            patch.object(
                encryption, "DIRETORIO_ORIGINAIS",
                self.originais
            ),
            patch.object(
                encryption, "DIRETORIO_CRIPTOGRAFADOS",
                self.criptografados
            ),
            patch.object(
                decryption, "DIRETORIO_CRIPTOGRAFADOS",
                self.criptografados
            ),
            patch.object(
                decryption, "DIRETORIO_RECUPERADOS",
                self.recuperados
            )
        ]

        for item in self.patches:
            item.start()
            self.addCleanup(item.stop)

    def hash_arquivo(self, caminho):
        return hashlib.sha256(
            caminho.read_bytes()
        ).hexdigest()

    def test_original_permanece_intacto(self):
        conteudo_original = self.arquivo_original.read_bytes()

        encryption.criptografar_copia(
            self.arquivo_original,
            self.chave
        )

        self.assertEqual(
            self.arquivo_original.read_bytes(),
            conteudo_original
        )

    def test_recuperacao_preserva_integridade(self):
        original_hash = self.hash_arquivo(
            self.arquivo_original
        )

        arquivo_criptografado = encryption.criptografar_copia(
            self.arquivo_original,
            self.chave
        )

        arquivo_recuperado = decryption.descriptografar_copia(
            arquivo_criptografado,
            self.chave
        )

        recuperado_hash = self.hash_arquivo(
            arquivo_recuperado
        )

        self.assertEqual(original_hash, recuperado_hash)

    def test_chave_incorreta_nao_recupera_arquivo(self):
        arquivo_criptografado = encryption.criptografar_copia(
            self.arquivo_original,
            self.chave
        )

        chave_incorreta = Fernet.generate_key()

        with self.assertRaises(ValueError):
            decryption.descriptografar_copia(
                arquivo_criptografado,
                chave_incorreta
            )

        self.assertFalse(
            (self.recuperados / "teste.txt").exists()
        )

    def test_rejeita_arquivo_fora_do_laboratorio(self):
        arquivo_externo = self.base / "externo.txt"
        arquivo_externo.write_text("Arquivo externo")

        with self.assertRaises(ValueError):
            encryption.criptografar_copia(
                arquivo_externo,
                self.chave
            )

    def test_impede_sobrescrita_de_copia(self):
        encryption.criptografar_copia(
            self.arquivo_original,
            self.chave
        )

        with self.assertRaises(FileExistsError):
            encryption.criptografar_copia(
                self.arquivo_original,
                self.chave
            )


if __name__ == "__main__":
    unittest.main()
