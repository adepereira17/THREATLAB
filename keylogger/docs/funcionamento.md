# Funcionamento do Módulo Keylogger

## 1. Inicialização do laboratório

A execução do módulo começa pelo arquivo `main.py`, responsável por inicializar a interface principal utilizando Tkinter.

O menu apresenta as funcionalidades disponíveis e permite abrir cada aplicação em uma janela independente.

Para iniciar o laboratório, execute o comando na raiz do projeto:

```powershell
python -m keylogger.src.main
```

Após a inicialização, o usuário pode selecionar o Snake Game, o Text Simulator ou o Log Viewer.

## 2. Execução do Snake Game

Ao selecionar a opção Snake Game, o sistema abre uma janela contendo o jogo.

A movimentação é controlada pelas teclas direcionais:

- Seta para cima;
- Seta para baixo;
- Seta para esquerda;
- Seta para direita.

O componente recebe os eventos de teclado por meio do mecanismo de eventos do Tkinter.

Quando uma tecla direcional válida é pressionada, o sistema verifica se o movimento é permitido e atualiza a direção da cobra.

O evento também é encaminhado ao `EventLogger`, que registra a tecla e identifica sua origem como `SNAKE_GAME`.

O jogo continua executando normalmente, independentemente da gravação dos registros.

## 3. Execução do Text Simulator

A opção Text Simulator abre uma interface de edição de texto.

O usuário pode digitar livremente dentro da área de edição. Os eventos recebidos pelo componente são identificados e encaminhados ao `EventLogger`.

O sistema reconhece caracteres imprimíveis e teclas especiais.

### 3.1. Tratamento dos eventos

As teclas especiais recebem identificações padronizadas para facilitar a interpretação dos registros.

| Tecla pressionada | Registro |
|---|---|
| Espaço | SPACE |
| Enter | ENTER |
| Tab | TAB |
| Backspace | BACKSPACE |
| Delete | DELETE |
| Escape | ESC |
| Seta para cima | UP |
| Seta para baixo | DOWN |
| Seta para esquerda | LEFT |
| Seta para direita | RIGHT |
| Home | HOME |
| End | END |

Os caracteres imprimíveis são registrados em letras maiúsculas.

A aplicação continua permitindo a edição normal do texto, enquanto os eventos são encaminhados ao componente de registro.

## 4. Registro dos eventos

O `EventLogger` centraliza o armazenamento dos eventos gerados pelas aplicações instrumentadas.

Quando recebe um evento, o componente obtém o horário atual e monta uma linha contendo:

- Horário do evento;
- Identificação da aplicação de origem;
- Tecla registrada.

O formato utilizado é:

```text
[HH:MM:SS] SOURCE: ORIGEM | KEY: TECLA
```

Exemplo:

```text
[14:10:01] SOURCE: SNAKE_GAME | KEY: UP
[14:10:02] SOURCE: TEXT_SIMULATOR | KEY: A
```

Os registros são armazenados no arquivo:

```text
keylogger/laboratorio/logs/log.txt
```

### 4.1. Inicialização do arquivo

Na inicialização do `EventLogger`, o sistema verifica a existência do diretório e do arquivo de registros.

Caso o diretório não exista, ele será criado automaticamente.

Caso o arquivo ainda não exista, será inicializado com o cabeçalho do laboratório e a data da sessão.

Se o arquivo já existir, os registros anteriores serão preservados.

Novos eventos são adicionados ao final do arquivo.

## 5. Consulta dos registros

A opção Log Viewer abre uma janela independente para consulta dos eventos armazenados.

Durante a inicialização, o componente verifica a existência do arquivo e carrega seu conteúdo.

A interface apresenta:

- Nome do arquivo consultado;
- Conteúdo dos registros;
- Destaque visual para diferentes origens;
- Quantidade de eventos encontrados.

O visualizador disponibiliza duas operações principais.

**Atualizar registros:** realiza uma nova leitura do arquivo para apresentar os eventos adicionados desde a última consulta.

**Ir para o final:** posiciona a visualização no final do conteúdo, facilitando a consulta dos eventos mais recentes.

O arquivo é apresentado em modo de leitura, sem permitir alterações diretamente pela interface.

## 6. Ciclo de vida dos eventos

O funcionamento integrado pode ser resumido nas seguintes etapas:

1. O usuário inicia o laboratório.
2. Seleciona uma aplicação instrumentada.
3. Interage com a aplicação por meio do teclado.
4. A aplicação recebe o evento.
5. O evento é encaminhado ao `EventLogger`.
6. O componente registra o horário, a origem e a tecla.
7. O registro é armazenado no arquivo local.
8. O usuário abre o Log Viewer para consultar os registros.

O processo se repete durante a utilização das aplicações.

## 7. Encerramento

O laboratório pode ser encerrado pela opção disponível no menu principal.

As janelas independentes também podem ser fechadas individualmente, retornando ao menu principal.

Os registros já gravados permanecem armazenados no arquivo local, permitindo consultas posteriores.

## 8. Limitações operacionais

O módulo realiza o registro exclusivamente dos eventos recebidos pelas aplicações instrumentadas.

O Snake Game registra eventos utilizados na movimentação do jogo, enquanto o Text Simulator registra eventos recebidos pela sua própria área de edição.

Não há captura global de teclado, monitoramento de outros processos, execução oculta ou transmissão automática dos registros.

O Log Viewer atua somente como interface de consulta do arquivo gerado pelo laboratório.