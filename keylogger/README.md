# THREATLAB Keylogger

Módulo do THREATLAB dedicado ao estudo do funcionamento de keyloggers, captura de eventos de teclado, armazenamento de registros e análise de atividades em aplicações instrumentadas.

## Visão geral

O THREATLAB Keylogger é um laboratório educacional desenvolvido em Python para demonstrar como eventos de teclado podem ser capturados, processados e armazenados por aplicações.

A implementação utiliza uma arquitetura composta por aplicações instrumentadas, um componente central de registro de eventos e uma interface independente para consulta dos registros.

O ambiente permite observar o comportamento da captura de teclado em diferentes contextos de interação, mantendo o processamento restrito às aplicações do próprio laboratório.

## Funcionalidades

- **Snake Game:** jogo interativo que registra os eventos de teclado utilizados durante sua execução.
- **Text Simulator:** editor de texto que demonstra a captura de teclas e caracteres digitados.
- **EventLogger:** componente responsável pelo registro padronizado dos eventos.
- **Log Viewer:** interface independente para consulta, atualização e análise dos registros.
- **Identificação de origem:** cada evento contém a identificação da aplicação responsável pelo registro.
- **Armazenamento local:** os registros são mantidos em arquivo de texto no ambiente do laboratório.

## Interface

### Menu principal

![Menu principal do THREATLAB Keylogger](evidencias/01-menu-principal.png)

### Snake Game

![Snake Game do THREATLAB](evidencias/02-snake-game.png)

### Text Simulator

![Text Simulator do THREATLAB](evidencias/03-text-simulator.png)

### Log Viewer

![Visualizador de registros do THREATLAB](evidencias/04-log-viewer.png)

### Testes automatizados

![Resultado dos testes automatizados](evidencias/05-testes-automatizados.png)

## Arquitetura

O módulo utiliza uma estrutura organizada em componentes independentes:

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
├── laboratorio/
│   └── logs/
├── tests/
│   ├── test_event_logger.py
│   └── test_log_viewer.py
├── evidencias/
├── docs/
│   ├── arquitetura.md
│   ├── funcionamento.md
│   ├── analise-tecnica.md
│   └── medidas-defensivas.md
└── README.md
```

### Fluxo de funcionamento

1. O usuário inicia o laboratório pelo menu principal.
2. Seleciona o Snake Game ou Text Simulator.
3. A aplicação registra os eventos de teclado recebidos em sua própria interface.
4. O EventLogger padroniza e armazena os registros.
5. O Log Viewer permite consultar os eventos registrados.

## Formato dos registros

Os eventos são armazenados em `laboratorio/logs/log.txt`.

Exemplo:

```text
THREATLAB KEYLOGGER
Session: 2026-12-26
============================================================

[15:30:10] SOURCE: SNAKE_GAME | KEY: UP
[15:30:12] SOURCE: SNAKE_GAME | KEY: LEFT
[15:31:05] SOURCE: TEXT_SIMULATOR | KEY: H
[15:31:06] SOURCE: TEXT_SIMULATOR | KEY: E
```

Cada registro contém:

- Horário do evento.
- Identificação da aplicação de origem.
- Tecla ou evento identificado.

## Tecnologias utilizadas

- **Python:** linguagem principal.
- **Tkinter:** desenvolvimento das interfaces gráficas.
- **Pathlib:** gerenciamento de diretórios e arquivos.
- **Datetime:** identificação temporal dos eventos.
- **Unittest:** execução dos testes automatizados.

## Execução

Execute o comando a partir do diretório raiz do projeto:

```powershell
python -m keylogger.src.main
```

O menu principal disponibiliza as opções de acesso às aplicações e ao visualizador de registros.

## Testes automatizados

Para executar os testes do módulo:

```powershell
python -m unittest discover -s keylogger/tests -v
```

A suíte contempla testes do componente EventLogger e verificações relacionadas à disponibilidade e ao conteúdo dos arquivos utilizados pelo Log Viewer.

**Resultado validado:** 7 testes aprovados.

## Escopo e segurança

O THREATLAB Keylogger foi desenvolvido para execução em ambiente controlado e demonstração educacional.

A captura de eventos está restrita às interfaces instrumentadas do próprio laboratório. O módulo não realiza monitoramento global do teclado, execução persistente em segundo plano ou transmissão automática dos registros.

Os arquivos gerados permanecem armazenados localmente, permitindo a análise do funcionamento sem monitoramento de outras aplicações.

## Documentação técnica

- [Arquitetura](docs/arquitetura.md)
- [Funcionamento](docs/funcionamento.md)
- [Análise técnica](docs/analise-tecnica.md)
- [Medidas defensivas](docs/medidas-defensivas.md)

## Objetivo do projeto

Demonstrar conceitos relacionados à captura de eventos de teclado, processamento de entradas, armazenamento de registros e análise de comportamentos associados a keyloggers, explorando também os riscos e as medidas defensivas aplicáveis a essa categoria de ameaça.