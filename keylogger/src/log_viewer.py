
import tkinter as tk
from tkinter import font

from .config import ARQUIVO_LOG


class LogViewer:
    # Identidade visual THREATLAB
    FUNDO = "#111827"
    PAINEL = "#1F2937"
    AZUL = "#60A5FA"
    TEXTO = "#E5E7EB"
    CINZA = "#9CA3AF"
    VERDE = "#22C55E"
    VERMELHO = "#EF4444"
    BRANCO = "#FFFFFF"

    def __init__(self, parent):
        self.parent = parent

        self.janela = tk.Toplevel(parent)
        self.janela.title("THREATLAB | Log Viewer")
        self.janela.geometry("850x600")
        self.janela.minsize(650, 450)
        self.janela.configure(bg=self.FUNDO)

        self.criar_interface()
        self.carregar_logs()

    def criar_interface(self):
        container = tk.Frame(
            self.janela,
            bg=self.FUNDO,
            padx=20,
            pady=15
        )
        container.pack(fill="both", expand=True)

        # Cabeçalho
        tk.Label(
            container,
            text="THREATLAB",
            font=("Segoe UI", 18, "bold"),
            bg=self.FUNDO,
            fg=self.AZUL
        ).pack()

        tk.Label(
            container,
            text="LOG VIEWER",
            font=("Segoe UI", 9, "bold"),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(pady=(0, 15))

        # Painel principal
        painel = tk.Frame(
            container,
            bg=self.PAINEL,
            padx=12,
            pady=12
        )
        painel.pack(fill="both", expand=True)

        # Barra superior do editor
        barra = tk.Frame(
            painel,
            bg=self.PAINEL
        )
        barra.pack(fill="x", pady=(0, 10))

        tk.Label(
            barra,
            text="  log.txt",
            font=("Segoe UI", 9, "bold"),
            bg=self.PAINEL,
            fg=self.TEXTO
        ).pack(side="left")

        self.label_status = tk.Label(
            barra,
            text="Aguardando leitura...",
            font=("Segoe UI", 9),
            bg=self.PAINEL,
            fg=self.CINZA
        )
        self.label_status.pack(side="right")

        # Área de registros
        editor_frame = tk.Frame(
            painel,
            bg=self.BRANCO
        )
        editor_frame.pack(fill="both", expand=True)

        self.editor = tk.Text(
            editor_frame,
            wrap="none",
            font=("Consolas", 10),
            bg="#111827",
            fg="#E5E7EB",
            insertbackground="#FFFFFF",
            selectbackground="#2563EB",
            relief="flat",
            padx=12,
            pady=12,
            state="disabled"
        )
        self.editor.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar_vertical = tk.Scrollbar(
            editor_frame,
            orient="vertical",
            command=self.editor.yview
        )
        scrollbar_vertical.pack(side="right", fill="y")

        scrollbar_horizontal = tk.Scrollbar(
            painel,
            orient="horizontal",
            command=self.editor.xview
        )
        scrollbar_horizontal.pack(fill="x")

        self.editor.configure(
            yscrollcommand=scrollbar_vertical.set,
            xscrollcommand=scrollbar_horizontal.set
        )

        # Cores para destacar os registros
        self.editor.tag_configure(
            "snake",
            foreground="#60A5FA"
        )

        self.editor.tag_configure(
            "text",
            foreground="#22C55E"
        )

        self.editor.tag_configure(
            "cabecalho",
            foreground="#F59E0B"
        )

        # Botões
        botoes = tk.Frame(
            container,
            bg=self.FUNDO
        )
        botoes.pack(fill="x", pady=(12, 0))

        tk.Button(
            botoes,
            text="ATUALIZAR REGISTROS",
            command=self.carregar_logs,
            font=("Segoe UI", 9, "bold"),
            bg="#2563EB",
            fg=self.BRANCO,
            activebackground="#1D4ED8",
            activeforeground=self.BRANCO,
            relief="flat",
            cursor="hand2",
            bd=0,
            padx=15,
            pady=9
        ).pack(side="left")

        tk.Button(
            botoes,
            text="IR PARA O FINAL",
            command=self.ir_para_final,
            font=("Segoe UI", 9, "bold"),
            bg="#374151",
            fg=self.BRANCO,
            activebackground="#4B5563",
            activeforeground=self.BRANCO,
            relief="flat",
            cursor="hand2",
            bd=0,
            padx=15,
            pady=9
        ).pack(side="left", padx=8)

        # Rodapé
        tk.Label(
            container,
            text="THREATLAB | Cybersecurity Research Lab",
            font=("Segoe UI", 8),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(pady=(12, 0))

    def carregar_logs(self):
        if not ARQUIVO_LOG.exists():
            conteudo = "Nenhum arquivo de registro encontrado."
        else:
            conteudo = ARQUIVO_LOG.read_text(
                encoding="utf-8"
            )

        self.editor.configure(state="normal")
        self.editor.delete("1.0", tk.END)

        for linha in conteudo.splitlines(keepends=True):
            inicio = self.editor.index(tk.END)

            self.editor.insert(tk.END, linha)

            if "THREATLAB KEYLOGGER" in linha or "Session:" in linha:
                self.editor.tag_add(
                    "cabecalho",
                    inicio,
                    tk.END
                )
            elif "SOURCE: SNAKE_GAME" in linha:
                self.editor.tag_add(
                    "snake",
                    inicio,
                    tk.END
                )
            elif "SOURCE: TEXT_SIMULATOR" in linha:
                self.editor.tag_add(
                    "text",
                    inicio,
                    tk.END
                )

        self.editor.configure(state="disabled")

        quantidade = sum(
            1 for linha in conteudo.splitlines()
            if "SOURCE:" in linha
        )

        self.label_status.config(
            text=f"{quantidade} eventos registrados",
            fg=self.VERDE
        )

    def ir_para_final(self):
        self.editor.see(tk.END)

    def fechar(self):
        self.janela.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    LogViewer(root)

    root.mainloop()
