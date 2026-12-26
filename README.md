# THREATLAB

### Cybersecurity Research Lab

Laboratório educacional desenvolvido em Python para simulação controlada, análise técnica e estudo de medidas defensivas contra ameaças digitais.

O THREATLAB reúne módulos independentes que exploram conceitos de segurança da informação por meio de aplicações práticas, permitindo compreender mecanismos associados a ameaças digitais, seus comportamentos e os controles necessários para reduzir riscos.

## Visão geral

O projeto foi estruturado para reunir diferentes experimentos de cibersegurança em um ambiente controlado, com foco em desenvolvimento, análise técnica, documentação e segurança.

Cada módulo possui implementação própria, documentação técnica, testes automatizados e evidências de execução.

## Módulos

### 1. Ransomware

Simulação controlada de criptografia e recuperação de arquivos utilizando criptografia simétrica.

**Funcionalidades:**
- Criptografia de cópias de arquivos de laboratório.
- Utilização de Fernet para proteção dos arquivos.
- Geração e gerenciamento de chave criptográfica.
- Recuperação dos arquivos em diretório separado.
- Interface gráfica para interação com o laboratório.
- Associação da extensão `.encrypted` ao ambiente de execução.

**Tecnologias:** Python, Tkinter, Cryptography e Unittest.

Documentação: [THREATLAB Ransomware](ransomware/README.md).

### 2. Keylogger

Laboratório de estudo sobre captura, processamento e armazenamento de eventos de teclado em aplicações instrumentadas.

**Funcionalidades:**
- Snake Game com registro de eventos de teclado.
- Text Simulator para demonstração da captura de entradas.
- EventLogger para padronização dos registros.
- Log Viewer para consulta e análise dos eventos.
- Identificação da origem de cada registro.
- Armazenamento local dos eventos.

**Tecnologias:** Python, Tkinter, Pathlib, Datetime e Unittest.

Documentação: [THREATLAB Keylogger](keylogger/README.md).

## Arquitetura do projeto

```text
THREATLAB/
├── ransomware/
│   ├── src/
│   ├── laboratorio/
│   ├── tests/
│   ├── evidencias/
│   ├── docs/
│   └── README.md
├── keylogger/
│   ├── src/
│   ├── laboratorio/
│   ├── tests/
│   ├── evidencias/
│   ├── docs/
│   └── README.md
├── scripts/
│   └── associar_threatlab.ps1
├── .gitignore
├── abrir_threatlab.bat
└── README.md
```

Os módulos possuem estrutura independente, permitindo evolução, manutenção e inclusão de novos experimentos sem comprometer a organização do projeto.

## Tecnologias e ferramentas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento dos módulos |
| Tkinter | Interfaces gráficas |
| Cryptography | Operações criptográficas do Ransomware |
| Fernet | Criptografia e recuperação de arquivos |
| Pathlib | Gerenciamento de arquivos e diretórios |
| Datetime | Registro temporal de eventos |
| Unittest | Testes automatizados |
| Git | Versionamento do projeto |

## Execução

O projeto foi desenvolvido para ambiente Windows com Python instalado.

Na raiz do repositório, execute o comando:

```powershell
python -m ransomware.src.main
```

Para iniciar o módulo Keylogger:

```powershell
python -m keylogger.src.main
```

O projeto também disponibiliza o arquivo `abrir_threatlab.bat` para facilitar o acesso ao ambiente principal.

## Testes automatizados

Cada módulo possui sua própria suíte de testes.

**Ransomware:**

```powershell
python -m unittest discover -s ransomware/tests -v
```

**Keylogger:**

```powershell
python -m unittest discover -s keylogger/tests -v
```

Os testes validam comportamentos específicos das implementações, incluindo operações com arquivos, registros de eventos e recuperação de dados.

## Documentação técnica

A documentação de cada módulo apresenta suas decisões arquiteturais, funcionamento, análise técnica e medidas defensivas.

**Ransomware**
- [Arquitetura](ransomware/docs/arquitetura.md)
- [Funcionamento](ransomware/docs/funcionamento.md)
- [Análise técnica](ransomware/docs/analise-tecnica.md)
- [Medidas defensivas](ransomware/docs/medidas-defensivas.md)
- [Associação com o Windows](ransomware/docs/associacao-windows.md)

**Keylogger**
- [Arquitetura](keylogger/docs/arquitetura.md)
- [Funcionamento](keylogger/docs/funcionamento.md)
- [Análise técnica](keylogger/docs/analise-tecnica.md)
- [Medidas defensivas](keylogger/docs/medidas-defensivas.md)

## Segurança e escopo

O THREATLAB foi concebido para execução em ambiente controlado, com foco educacional e análise técnica.

As implementações adotam limites específicos para reduzir riscos durante os experimentos:

- O Ransomware opera exclusivamente sobre cópias de arquivos previamente disponibilizados no laboratório.
- Os arquivos originais são preservados.
- A recuperação ocorre em diretório separado.
- O Keylogger registra eventos somente nas aplicações instrumentadas do próprio laboratório.
- Não há monitoramento global do teclado ou transmissão automática dos registros.
- Os módulos não implementam mecanismos de persistência ou execução oculta.

O projeto não tem como objetivo disponibilizar ferramentas para comprometimento de sistemas ou coleta não autorizada de informações.

## Objetivos do projeto

O desenvolvimento do THREATLAB envolve conhecimentos e práticas relacionadas a:

- Desenvolvimento de aplicações em Python.
- Fundamentos de criptografia e segurança de arquivos.
- Análise de ameaças digitais.
- Captura e processamento de eventos.
- Desenvolvimento de interfaces gráficas.
- Organização modular e separação de responsabilidades.
- Testes automatizados.
- Documentação técnica.
- Princípios de segurança por projeto.

## Autor

**Adenilson Pereira**

- GitHub: [github.com/adepereira17](https://github.com/adepereira17)
- LinkedIn: [in/adenilson-pereira](https://www.linkedin.com/in/adenilson-pereira/)
