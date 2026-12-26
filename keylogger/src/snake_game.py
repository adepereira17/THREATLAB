
import random
import tkinter as tk

from .event_logger import EventLogger


class SnakeGame:
    # Identidade visual THREATLAB
    FUNDO = "#111827"
    PAINEL = "#1F2937"
    AZUL = "#60A5FA"
    VERDE = "#22C55E"
    VERMELHO = "#EF4444"
    TEXTO = "#E5E7EB"
    CINZA = "#9CA3AF"

    TAMANHO_CELULA = 20
    COLUNAS = 25
    LINHAS = 20

    VELOCIDADE = 120

    def __init__(self, parent):
        self.parent = parent
        self.janela = tk.Toplevel(parent)
        self.janela.title("THREATLAB | Snake Game")
        self.janela.configure(bg=self.FUNDO)
        self.janela.resizable(False, False)

        self.largura = self.COLUNAS * self.TAMANHO_CELULA
        self.altura = self.LINHAS * self.TAMANHO_CELULA

        self.direcao = "Right"
        self.proxima_direcao = "Right"
        self.pontuacao = 0
        self.executando = False
        self.timer = None

        self.criar_interface()
        self.iniciar_jogo()

        self.logger = EventLogger()

    def criar_interface(self):
        container = tk.Frame(
            self.janela,
            bg=self.FUNDO,
            padx=20,
            pady=15
        )
        container.pack()

        tk.Label(
            container,
            text="THREATLAB",
            font=("Segoe UI", 18, "bold"),
            bg=self.FUNDO,
            fg=self.AZUL
        ).pack()

        tk.Label(
            container,
            text="SNAKE GAME",
            font=("Segoe UI", 9, "bold"),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(pady=(0, 12))

        self.label_pontuacao = tk.Label(
            container,
            text="PONTUAÇÃO: 0",
            font=("Segoe UI", 11, "bold"),
            bg=self.FUNDO,
            fg=self.TEXTO
        )
        self.label_pontuacao.pack(pady=8)

        self.canvas = tk.Canvas(
            container,
            width=self.largura,
            height=self.altura,
            bg=self.PAINEL,
            highlightthickness=2,
            highlightbackground=self.AZUL
        )
        self.canvas.pack()

        tk.Label(
            container,
            text="Use as setas do teclado para movimentar",
            font=("Segoe UI", 9),
            bg=self.FUNDO,
            fg=self.CINZA
        ).pack(pady=10)

        self.botao_reiniciar = tk.Button(
            container,
            text="REINICIAR PARTIDA",
            command=self.iniciar_jogo,
            font=("Segoe UI", 10, "bold"),
            bg="#2563EB",
            fg="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            bd=0,
            padx=15,
            pady=9
        )
        self.botao_reiniciar.pack(pady=5)

        self.janela.bind("<KeyPress>", self.processar_tecla)
        self.janela.protocol(
            "WM_DELETE_WINDOW",
            self.fechar_jogo
        )

    def iniciar_jogo(self):
        if self.timer is not None:
            self.janela.after_cancel(self.timer)
            self.timer = None

        centro_x = self.COLUNAS // 2
        centro_y = self.LINHAS // 2

        self.cobra = [
            (centro_x, centro_y),
            (centro_x - 1, centro_y),
            (centro_x - 2, centro_y)
        ]

        self.direcao = "Right"
        self.proxima_direcao = "Right"
        self.pontuacao = 0
        self.executando = True

        self.gerar_comida()
        self.atualizar_pontuacao()
        self.desenhar()

        self.timer = self.janela.after(
            self.VELOCIDADE,
            self.atualizar_jogo
        )

        self.janela.focus_force()

    def gerar_comida(self):
        posicoes_livres = [
            (x, y)
            for x in range(self.COLUNAS)
            for y in range(self.LINHAS)
            if (x, y) not in self.cobra
        ]

        if not posicoes_livres:
            self.finalizar_jogo(vitoria=True)
            return

        self.comida = random.choice(posicoes_livres)

    def processar_tecla(self, evento):
        direcoes = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0)
        }

        if evento.keysym not in direcoes:
            return

        atual = direcoes[self.direcao]
        nova = direcoes[evento.keysym]

        if nova == (-atual[0], -atual[1]):
            return

        self.proxima_direcao = evento.keysym

        self.logger.registrar_evento(
            "SNAKE_GAME",
            evento.keysym.upper()
        )

    def atualizar_jogo(self):
        if not self.executando:
            return

        self.direcao = self.proxima_direcao

        movimentos = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0)
        }

        dx, dy = movimentos[self.direcao]
        cabeca_x, cabeca_y = self.cobra[0]

        nova_cabeca = (
            cabeca_x + dx,
            cabeca_y + dy
        )

        comeu = nova_cabeca == self.comida

        corpo_verificado = (
            self.cobra if comeu else self.cobra[:-1]
        )

        if (
            nova_cabeca[0] < 0
            or nova_cabeca[0] >= self.COLUNAS
            or nova_cabeca[1] < 0
            or nova_cabeca[1] >= self.LINHAS
            or nova_cabeca in corpo_verificado
        ):
            self.finalizar_jogo()
            return

        self.cobra.insert(0, nova_cabeca)

        if comeu:
            self.pontuacao += 10
            self.gerar_comida()
            self.atualizar_pontuacao()
        else:
            self.cobra.pop()

        self.desenhar()

        if self.executando:
            self.timer = self.janela.after(
                self.VELOCIDADE,
                self.atualizar_jogo
            )

    def atualizar_pontuacao(self):
        self.label_pontuacao.config(
            text=f"PONTUAÇÃO: {self.pontuacao}"
        )

    def desenhar(self):
        self.canvas.delete("all")

        # Grade do tabuleiro
        for x in range(0, self.largura, self.TAMANHO_CELULA):
            self.canvas.create_line(
                x, 0, x, self.altura,
                fill="#263449"
            )

        for y in range(0, self.altura, self.TAMANHO_CELULA):
            self.canvas.create_line(
                0, y, self.largura, y,
                fill="#263449"
            )

        # Comida
        comida_x, comida_y = self.comida

        self.canvas.create_oval(
            comida_x * self.TAMANHO_CELULA + 3,
            comida_y * self.TAMANHO_CELULA + 3,
            (comida_x + 1) * self.TAMANHO_CELULA - 3,
            (comida_y + 1) * self.TAMANHO_CELULA - 3,
            fill=self.VERMELHO,
            outline=""
        )

        # Cobrinha
        for indice, (x, y) in enumerate(self.cobra):
            cor = self.AZUL if indice == 0 else self.VERDE

            self.canvas.create_rectangle(
                x * self.TAMANHO_CELULA + 2,
                y * self.TAMANHO_CELULA + 2,
                (x + 1) * self.TAMANHO_CELULA - 2,
                (y + 1) * self.TAMANHO_CELULA - 2,
                fill=cor,
                outline=""
            )

    def finalizar_jogo(self, vitoria=False):
        self.executando = False
        self.timer = None

        mensagem = (
            "VOCÊ VENCEU!"
            if vitoria
            else "FIM DE JOGO"
        )

        self.canvas.create_rectangle(
            35,
            self.altura // 2 - 45,
            self.largura - 35,
            self.altura // 2 + 45,
            fill=self.FUNDO,
            outline=self.AZUL,
            width=2
        )

        self.canvas.create_text(
            self.largura // 2,
            self.altura // 2 - 12,
            text=mensagem,
            fill=self.TEXTO,
            font=("Segoe UI", 17, "bold")
        )

        self.canvas.create_text(
            self.largura // 2,
            self.altura // 2 + 18,
            text=f"Pontuação final: {self.pontuacao}",
            fill=self.CINZA,
            font=("Segoe UI", 10)
        )

    def fechar_jogo(self):
        self.executando = False

        if self.timer is not None:
            self.janela.after_cancel(self.timer)

        self.janela.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    SnakeGame(root)

    root.mainloop()
