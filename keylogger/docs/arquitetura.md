# Arquitetura do Módulo Keylogger

## 1. Visão geral

O módulo Keylogger integra o THREATLAB e tem como objetivo demonstrar, em ambiente educacional controlado, conceitos relacionados ao monitoramento de eventos de teclado, registro de entradas e análise de informações capturadas por aplicações.

A implementação utiliza aplicações instrumentadas pelo próprio laboratório. Os eventos são registrados exclusivamente quando ocorrem dentro dessas aplicações, sem monitoramento global do teclado ou coleta de entradas de outros programas do sistema operacional.

A arquitetura foi organizada em componentes independentes, permitindo separar a geração de eventos, o armazenamento dos registros e sua visualização.

## 2. Organização dos componentes

O módulo é dividido em três aplicações principais e um componente central de registro.

### 2.1. Menu principal (`main.py`)

Responsável pela inicialização do módulo e pela disponibilização das funcionalidades por meio de uma interface gráfica.

Apresenta quatro opções:

- **Snake Game:** inicia o jogo utilizado para demonstrar o registro de eventos de movimentação.
- **Text Simulator:** abre um editor de texto para demonstrar o registro de diferentes tipos de teclas.
- **Log Viewer:** apresenta os registros produzidos pelas aplicações.
- **Encerrar laboratório:** finaliza a aplicação principal.

Cada funcionalidade é iniciada em uma janela independente.

### 2.2. Snake Game (`snake_game.py`)

Implementa um jogo da cobrinha utilizando Tkinter.

O jogo recebe eventos de teclado por meio dos mecanismos de eventos da própria janela. As teclas direcionais são utilizadas para controlar a movimentação do personagem.

Os eventos válidos são encaminhados ao componente `EventLogger`, identificados pela origem `SNAKE_GAME`.

Além da demonstração de captura de eventos, o componente implementa movimentação, geração de alimentos, pontuação, colisões e reinicialização da partida.

### 2.3. Text Simulator (`text_simulator.py`)

Implementa um editor de texto com interface gráfica própria, inspirado em editores convencionais.

A aplicação permite a digitação de textos e o registro dos eventos recebidos pela área de edição.

São contemplados caracteres imprimíveis e teclas especiais, como:

- Espaço;
- Enter;
- Tab;
- Backspace;
- Delete;
- Setas direcionais;
- Home e End;
- Page Up e Page Down.

Os eventos são encaminhados ao `EventLogger` com a identificação `TEXT_SIMULATOR`.

### 2.4. EventLogger (`event_logger.py`)

É o componente central responsável pelo armazenamento dos eventos gerados pelas aplicações instrumentadas.

Suas responsabilidades incluem:

- Criar automaticamente o diretório de registros quando necessário.
- Inicializar o arquivo de log quando ele ainda não existir.
- Registrar horário, origem e identificação da tecla.
- Preservar os registros anteriores durante novas inicializações.
- Centralizar os eventos em um único arquivo.

O componente não realiza captura independente de teclado. Ele recebe explicitamente os eventos encaminhados pelas aplicações do laboratório.

### 2.5. Log Viewer (`log_viewer.py`)

Implementa uma interface independente para consulta dos registros armazenados.

Suas funcionalidades incluem:

- Carregar o conteúdo do arquivo de log.
- Exibir os eventos registrados.
- Diferenciar visualmente as origens dos eventos.
- Apresentar a quantidade de registros encontrados.
- Atualizar manualmente a visualização.
- Navegar até o final do arquivo.

O visualizador opera em modo de leitura e não altera o conteúdo original dos registros.

## 3. Estrutura de diretórios

```text
keylogger/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── snake_game.py
│   ├── text_simulator.py
│   ├── event_logger.py
│   └── log_viewer.py
│
├── laboratorio/
│   └── logs/
│       └── log.txt
│
├── tests/
│   ├── test_event_logger.py
│   └── test_log_viewer.py
│
├── evidencias/
│
├── docs/
│   ├── arquitetura.md
│   ├── funcionamento.md
│   ├── analise-tecnica.md
│   └── medidas-defensivas.md
│
└── README.md
```

## 4. Fluxo de funcionamento

O fluxo de execução começa no menu principal. A partir dele, o usuário seleciona uma das aplicações disponíveis.

O Snake Game e o Text Simulator recebem eventos de teclado dentro de seus próprios componentes gráficos. Esses eventos são encaminhados ao `EventLogger`, que realiza a gravação no arquivo centralizado.

O Log Viewer realiza a leitura desse mesmo arquivo e apresenta os registros ao usuário.

### Fluxo lógico

```text
                 MENU PRINCIPAL
                       |
          +------------+------------+
          |            |            |
          v            v            v
      SNAKE GAME  TEXT SIMULATOR  LOG VIEWER
          |            |            |
          v            v            v
      Eventos       Eventos      Leitura
      do jogo       do editor    do arquivo
          |            |
          +-----+------+
                |
                v
           EVENT LOGGER
                |
                v
             LOG.TXT
```

## 5. Formato dos registros

Os eventos são armazenados em formato textual, com identificação de horário, origem e tecla.

Exemplo:

```text
THREATLAB KEYLOGGER
Session: 2026-12-26
============================================================

[14:10:01] SOURCE: SNAKE_GAME | KEY: UP
[14:10:02] SOURCE: SNAKE_GAME | KEY: LEFT
[14:11:15] SOURCE: TEXT_SIMULATOR | KEY: H
[14:11:15] SOURCE: TEXT_SIMULATOR | KEY: E
[14:11:16] SOURCE: TEXT_SIMULATOR | KEY: ENTER
```

A identificação da origem permite distinguir os eventos produzidos por cada aplicação.

## 6. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Tkinter | Interfaces gráficas |
| pathlib | Gerenciamento de caminhos e arquivos |
| datetime | Registro de data e horário |
| unittest | Testes automatizados |

## 7. Decisões arquiteturais

A implementação adota algumas decisões para manter o projeto organizado, previsível e adequado ao ambiente educacional.

**Separação de responsabilidades:** cada componente possui uma finalidade específica, reduzindo o acoplamento entre as aplicações.

**Registro centralizado:** todos os eventos são encaminhados ao mesmo componente de armazenamento.

**Identificação de origem:** cada aplicação informa sua identificação ao registrar um evento, permitindo rastreabilidade.

**Persistência local:** os registros são armazenados em arquivo textual dentro do diretório do laboratório.

**Interfaces independentes:** cada funcionalidade possui sua própria janela, sem substituir ou reutilizar indevidamente a interface de outra aplicação.

**Captura delimitada:** o registro ocorre somente dentro das aplicações instrumentadas pelo THREATLAB. Não existe monitoramento global do teclado, persistência em segundo plano ou envio automático de registros.

## 8. Escopo e limitações

O módulo demonstra conceitos relacionados ao funcionamento de keyloggers por meio de aplicações controladas e instrumentadas.

A implementação não monitora entradas realizadas em aplicações externas, como Bloco de Notas ou Notepad++, nem captura eventos fora das janelas do laboratório.

Essa delimitação permite estudar o fluxo de eventos, o armazenamento e a visualização de registros sem implementar monitoramento indiscriminado do sistema operacional.

A arquitetura também permite futuras expansões, como novos simuladores de entrada, filtros de registros e recursos adicionais de análise.