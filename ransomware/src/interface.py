
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

from .decryption import descriptografar_copia


class InterfaceRansomware:

    def __init__(self, arquivo_criptografado: Path):
        self.arquivo = Path(arquivo_criptografado)

        self.janela = tk.Tk()
        self.janela.title("THREATLAB | Recuperação de Arquivo")
        self.janela.geometry("600x650")
        self.janela.minsize(560, 620)
        self.janela.configure(bg="#111827")

        self.criar_interface()

    def criar_interface(self):

        painel_principal = tk.Frame(
            self.janela,
            bg="#111827",
            padx=40,
            pady=25
        )
        painel_principal.pack(fill="both", expand=True)

        painel_principal.columnconfigure(0, weight=1)

        # Identificação do laboratório
        tk.Label(
            painel_principal,
            text="THREATLAB",
            font=("Segoe UI", 22, "bold"),
            fg="#60A5FA",
            bg="#111827"
        ).grid(row=0, column=0, pady=(5, 5))

        tk.Label(
            painel_principal,
            text="SIMULAÇÃO DE RANSOMWARE",
            font=("Segoe UI", 9, "bold"),
            fg="#9CA3AF",
            bg="#111827"
        ).grid(row=1, column=0, pady=(0, 30))

        # Aviso principal
        tk.Label(
            painel_principal,
            text="ARQUIVO CRIPTOGRAFADO!",
            font=("Segoe UI", 20, "bold"),
            fg="#F87171",
            bg="#111827"
        ).grid(row=2, column=0, pady=10)

        tk.Label(
            painel_principal,
            text=(
                "Este arquivo foi criptografado durante uma "
                "simulação controlada de segurança."
            ),
            font=("Segoe UI", 10),
            fg="#E5E7EB",
            bg="#111827",
            wraplength=460,
            justify="center"
        ).grid(row=3, column=0, pady=(5, 20))

        # Informações do arquivo
        painel_informacoes = tk.Frame(
            painel_principal,
            bg="#1F2937",
            padx=20,
            pady=15
        )
        painel_informacoes.grid(
            row=4,
            column=0,
            sticky="ew",
            pady=10
        )

        self.adicionar_informacao(
            painel_informacoes,
            0,
            "Arquivo selecionado:",
            self.arquivo.name
        )

        self.adicionar_informacao(
            painel_informacoes,
            1,
            "Algoritmo:",
            "Fernet (AES-128-CBC + HMAC)"
        )

        self.adicionar_informacao(
            painel_informacoes,
            2,
            "Status:",
            "Aguardando recuperação"
        )

        # Campo da chave
        tk.Label(
            painel_principal,
            text="CHAVE DE RECUPERAÇÃO",
            font=("Segoe UI", 10, "bold"),
            fg="#E5E7EB",
            bg="#111827"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            pady=(25, 8)
        )

        self.campo_chave = tk.Entry(
            painel_principal,
            font=("Consolas", 11),
            show="*",
            bg="#1F2937",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            relief="flat"
        )

        self.campo_chave.grid(
            row=6,
            column=0,
            sticky="ew",
            ipady=12
        )

        # Botão de recuperação
        self.botao_recuperar = tk.Button(
            painel_principal,
            text="DESCRIPTOGRAFAR ARQUIVO",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            command=self.recuperar_arquivo
        )

        self.botao_recuperar.grid(
            row=7,
            column=0,
            sticky="ew",
            ipady=12,
            pady=(20, 25)
        )

        # Rodapé
        tk.Label(
            painel_principal,
            text=(
                "THREATLAB | Ambiente controlado\n"
                "Nenhum arquivo original é alterado."
            ),
            font=("Segoe UI", 8),
            fg="#6B7280",
            bg="#111827",
            justify="center"
        ).grid(row=8, column=0, pady=(10, 0))

        self.campo_chave.focus_set()

    def adicionar_informacao(
        self,
        painel,
        linha,
        titulo,
        valor
    ):

        tk.Label(
            painel,
            text=titulo,
            font=("Segoe UI", 9),
            fg="#9CA3AF",
            bg="#1F2937"
        ).grid(
            row=linha * 2,
            column=0,
            sticky="w",
            pady=(5, 0)
        )

        tk.Label(
            painel,
            text=valor,
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg="#1F2937",
            wraplength=450,
            justify="left"
        ).grid(
            row=linha * 2 + 1,
            column=0,
            sticky="w",
            pady=(0, 5)
        )

    def recuperar_arquivo(self):

        chave = self.campo_chave.get().strip()

        if not chave:
            messagebox.showwarning(
                "Chave necessária",
                "Informe a chave de recuperação.",
                parent=self.janela
            )
            return

        try:
            caminho_recuperado = descriptografar_copia(
                self.arquivo,
                chave.encode("utf-8")
            )

            messagebox.showinfo(
                "Recuperação concluída",
                f"Arquivo recuperado com sucesso!\n\n"
                f"Local:\n{caminho_recuperado}",
                parent=self.janela
            )

            self.janela.destroy()

        except (
            ValueError,
            FileNotFoundError,
            FileExistsError
        ) as erro:

            messagebox.showerror(
                "Falha na recuperação",
                str(erro),
                parent=self.janela
            )

        except Exception as erro:

            messagebox.showerror(
                "Erro inesperado",
                f"Não foi possível recuperar o arquivo:\n{erro}",
                parent=self.janela
            )

    def executar(self):
        self.janela.mainloop()
