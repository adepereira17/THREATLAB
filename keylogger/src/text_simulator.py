
import tkinter as tk
from tkinter import font

from .event_logger import EventLogger


class TextSimulator:
    # Identidade visual THREATLAB
    FUNDO = "#111827"
    PAINEL = "#1F2937"
    AZUL = "#60A5FA"
    TEXTO = "#E5E7EB"
    CINZA = "#9CA3AF"
    BRANCO = "#FFFFFF"

    def __init__(self, parent):
        self.parent = parent
        self.logger = EventLogger()

        self.janela = tk.Toplevel(parent)
        self.janela.title("THREATLAB | Text Simulator")
        self.janela.geometry("750x550")
        self.janela.minsize(600, 400)
        self.janela.configure(bg=self.FUNDO)

        self.criar_interface()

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
            text="TEXT SIMULATOR",
            font=("Segoe UI", 9, "bold"),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(pady=(0, 15))

        # Painel do editor
        editor_frame = tk.Frame(
            container,
            bg=self.PAINEL,
            padx=2,
            pady=2
        )
        editor_frame.pack(fill="both", expand=True)

        # Barra de título do editor
        tk.Label(
            editor_frame,
            text="  Untitled - Text Editor",
            font=("Segoe UI", 9),
            bg=self.PAINEL,
            fg=self.TEXTO,
            anchor="w"
        ).pack(fill="x", pady=(5, 8))

        # Área de texto
        area_frame = tk.Frame(editor_frame, bg=self.BRANCO)
        area_frame.pack(fill="both", expand=True)

        self.editor = tk.Text(
            area_frame,
            wrap="word",
            font=("Consolas", 11),
            bg="#FFFFFF",
            fg="#111827",
            insertbackground="#111827",
            relief="flat",
            padx=12,
            pady=12,
            undo=True
        )
        self.editor.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = tk.Scrollbar(
            area_frame,
            command=self.editor.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.editor.configure(
            yscrollcommand=scrollbar.set
        )

        # Barra inferior
        rodape = tk.Frame(
            container,
            bg=self.FUNDO
        )
        rodape.pack(fill="x", pady=(10, 0))

        tk.Label(
            rodape,
            text="Ambiente de digitação controlado",
            font=("Segoe UI", 9),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(side="left")

        tk.Label(
            rodape,
            text="THREATLAB | Cybersecurity Research Lab",
            font=("Segoe UI", 8),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(side="right")

        # Registro dos eventos da própria área de edição
        self.editor.bind(
            "<KeyPress>",
            self.registrar_tecla
        )

        self.editor.focus_set()

    def registrar_tecla(self, evento):
        teclas_especiais = {
            "space": "SPACE",
            "Return": "ENTER",
            "Tab": "TAB",
            "BackSpace": "BACKSPACE",
            "Delete": "DELETE",
            "Escape": "ESC",
            "Up": "UP",
            "Down": "DOWN",
            "Left": "LEFT",
            "Right": "RIGHT",
            "Home": "HOME",
            "End": "END",
            "Prior": "PAGE_UP",
            "Next": "PAGE_DOWN"
        }

        tecla = teclas_especiais.get(evento.keysym)

        if tecla is None:
            if evento.char and evento.char.isprintable():
                tecla = evento.char.upper()
            else:
                tecla = evento.keysym.upper()

        self.logger.registrar_evento(
            "TEXT_SIMULATOR",
            tecla
        )


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    TextSimulator(root)

    root.mainloop()
