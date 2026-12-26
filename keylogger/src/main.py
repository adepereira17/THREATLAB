
import tkinter as tk
from tkinter import font

from .snake_game import SnakeGame
from .text_simulator import TextSimulator
from .log_viewer import LogViewer

class ThreatLabKeylogger:
    # Identidade visual THREATLAB
    FUNDO = "#111827"
    PAINEL = "#1F2937"
    AZUL = "#60A5FA"
    BOTAO = "#2563EB"
    BOTAO_ATIVO = "#1D4ED8"
    TEXTO = "#E5E7EB"
    CINZA = "#9CA3AF"
    RODAPE = "#6B7280"
    BRANCO = "#FFFFFF"

    def __init__(self, root):
        self.root = root
        self.root.title("THREATLAB | Keylogger Laboratory")
        self.root.geometry("560x570")
        self.root.resizable(False, False)
        self.root.configure(bg=self.FUNDO)

        self.configurar_fontes()
        self.criar_interface()

    def configurar_fontes(self):
        self.fonte_titulo = font.Font(
            family="Segoe UI",
            size=20,
            weight="bold"
        )

        self.fonte_subtitulo = font.Font(
            family="Segoe UI",
            size=9,
            weight="bold"
        )

        self.fonte_botao = font.Font(
            family="Segoe UI",
            size=11,
            weight="bold"
        )

        self.fonte_normal = font.Font(
            family="Segoe UI",
            size=10
        )

    def criar_botao(self, parent, texto, comando):
        return tk.Button(
            parent,
            text=texto,
            command=comando,
            font=self.fonte_botao,
            bg=self.BOTAO,
            fg=self.BRANCO,
            activebackground=self.BOTAO_ATIVO,
            activeforeground=self.BRANCO,
            relief="flat",
            cursor="hand2",
            bd=0,
            pady=12
        )

    def criar_interface(self):
        container = tk.Frame(
            self.root,
            bg=self.FUNDO,
            padx=40,
            pady=25
        )
        container.pack(fill="both", expand=True)

        # Cabeçalho
        tk.Label(
            container,
            text="THREATLAB",
            font=self.fonte_titulo,
            bg=self.FUNDO,
            fg=self.AZUL
        ).pack(pady=(5, 3))

        tk.Label(
            container,
            text="KEYLOGGER LABORATORY",
            font=self.fonte_subtitulo,
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(pady=(0, 25))

        # Painel principal
        painel = tk.Frame(
            container,
            bg=self.PAINEL,
            padx=25,
            pady=25
        )
        painel.pack(fill="x", pady=10)

        tk.Label(
            painel,
            text="MENU PRINCIPAL",
            font=("Segoe UI", 13, "bold"),
            bg=self.PAINEL,
            fg=self.TEXTO
        ).pack(pady=(0, 20))

        self.criar_botao(
            painel,
            "SNAKE GAME",
            self.abrir_jogo
        ).pack(fill="x", pady=7)

        self.criar_botao(
            painel, 
            "TEXT SIMULATOR",
            self.abrir_simulador
        ).pack(fill="x", pady=7)

        self.criar_botao(
            painel,
            "LOG VIEWER",
            self.abrir_visualizador
        ).pack(fill="x", pady=7)

        self.criar_botao(
            painel,
            "ENCERRAR LABORATÓRIO",
            self.root.destroy
        ).pack(fill="x", pady=(20, 5))

        # Rodapé
        tk.Label(
            container,
            text="Ambiente educacional controlado",
            font=self.fonte_normal,
            bg=self.FUNDO,
            fg=self.RODAPE
        ).pack(side="bottom", pady=10)

        tk.Label(
            container,
            text="THREATLAB | Cybersecurity Research Lab",
            font=("Segoe UI", 8),
            bg=self.FUNDO,
            fg=self.RODAPE
        ).pack(side="bottom")

    def abrir_jogo(self):
        SnakeGame(self.root)

    def abrir_simulador(self):
        TextSimulator(self.root)
    
    def abrir_visualizador(self):
        LogViewer(self.root)


def main():
    root = tk.Tk()
    ThreatLabKeylogger(root)
    root.mainloop()


if __name__ == "__main__":
    main()
