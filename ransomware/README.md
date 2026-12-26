# THREATLAB | Ransomware Simulator

**Simulação controlada, análise técnica e recuperação de arquivos utilizando criptografia simétrica.**

## Visão geral

O Ransomware Simulator é um módulo do THREATLAB desenvolvido em Python para demonstrar mecanismos de criptografia de arquivos, gerenciamento de chaves e recuperação de dados.

A aplicação reproduz, em ambiente controlado, características técnicas associadas ao funcionamento de ransomware, permitindo estudar seus mecanismos e compreender a importância das medidas defensivas.

A implementação utiliza a biblioteca Cryptography e o mecanismo Fernet, mantendo os arquivos originais preservados durante os experimentos.

## Funcionalidades

- Geração de chaves criptográficas utilizando Fernet.
- Criptografia de cópias de arquivos de teste.
- Interface gráfica para simulação de recuperação.
- Abertura de arquivos `.encrypted` por duplo clique no Windows.
- Validação de chaves e integridade dos dados.
- Restrição das operações aos diretórios do laboratório.
- Proteção contra sobrescrita de arquivos existentes.
- Testes automatizados com `unittest`.

## Demonstração

### 1. Estrutura do laboratório

Organização dos diretórios utilizados para armazenar arquivos originais, cópias criptografadas, arquivos recuperados e chaves criptográficas.

![Estrutura do laboratório](evidencias/01-estrutura-laboratorio.png)

### 2. Testes automatizados

Execução da suíte de testes, validando a preservação dos arquivos originais, a integridade dos dados recuperados e os controles implementados.

![Testes automatizados](evidencias/02-testes-automatizados.png)

### 3. Interface de recuperação

Interface gráfica do THREATLAB apresentada ao abrir um arquivo criptografado, com identificação do arquivo e campo para inserção da chave.

![Interface de recuperação](evidencias/03-interface-ransomware.png)

### 4. Recuperação de arquivo

Demonstração do processo de descriptografia e recuperação de um arquivo utilizando a chave Fernet correspondente.

![Recuperação de arquivo](evidencias/04-recuperacao-arquivo.png)

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal. |
| Cryptography | Implementação dos mecanismos criptográficos. |
| Fernet | Criptografia simétrica e autenticação dos dados. |
| AES-128-CBC | Criptografia do conteúdo. |
| HMAC-SHA256 | Autenticação e integridade. |
| Tkinter | Interface gráfica. |
| unittest | Testes automatizados. |
| PowerShell | Associação da extensão `.encrypted` ao Windows. |

## Arquitetura

```text
ransomware/
│
├── src/
│   ├── config.py
│   ├── encryption.py
│   ├── decryption.py
│   ├── executor.py
│   ├── interface.py
│   └── main.py
│
├── laboratorio/
│   ├── arquivos_originais/
│   ├── arquivos_criptografados/
│   ├── arquivos_recuperados/
│   └── chaves/
│
├── tests/
│   └── test_encryption.py
│
├── evidencias/
│   ├── 01-estrutura-laboratorio.png
│   ├── 02-testes-automatizados.png
│   ├── 03-interface-ransomware.png
│   └── 04-recuperacao-arquivo.png
│
├── docs/
│   ├── arquitetura.md
│   ├── associacao-windows.md
│   ├── funcionamento.md
│   ├── analise-tecnica.md
│   └── medidas-defensivas.md
│
└── README.md
```

### Componentes principais

| Componente | Responsabilidade |
|---|---|
| `config.py` | Centralização dos diretórios e configurações. |
| `encryption.py` | Geração de chave e criptografia de cópias. |
| `decryption.py` | Validação e recuperação dos arquivos. |
| `executor.py` | Coordenação da simulação de criptografia. |
| `interface.py` | Interface gráfica de recuperação. |
| `main.py` | Inicialização da interface a partir de um arquivo informado. |

## Requisitos

- Python 3.10 ou superior.
- Windows para utilização da integração por duplo clique.
- Biblioteca Python `cryptography`.

Instale a dependência:

```powershell
python -m pip install cryptography
```

## Execução

Todos os comandos devem ser executados a partir da raiz do projeto THREATLAB.

### 1. Preparar os arquivos de teste

Adicione os arquivos que serão utilizados nos experimentos em:

```text
ransomware/laboratorio/arquivos_originais/
```

Utilize exclusivamente arquivos preparados para o laboratório.

### 2. Executar a criptografia

```powershell
python -m ransomware.src.executor
```

O executor gera uma chave Fernet e cria cópias criptografadas dos arquivos de teste.

Os resultados são armazenados em:

```text
ransomware/laboratorio/arquivos_criptografados/
```

A chave é armazenada localmente em:

```text
ransomware/laboratorio/chaves/chave.key
```

### 3. Abrir a interface de recuperação

Após configurar a associação com o Windows, abra um arquivo `.encrypted` com dois cliques.

Também é possível iniciar a interface pelo terminal:

```powershell
python -m ransomware.src.main "ransomware/laboratorio/arquivos_criptografados/arquivo.txt.encrypted"
```

Substitua o nome pelo arquivo existente no laboratório.

### 4. Recuperar o arquivo

Na interface gráfica:

1. Informe o conteúdo da chave armazenada em `chave.key`.
2. Clique em **DESCRIPTOGRAFAR ARQUIVO**.
3. Verifique o arquivo recuperado em:

```text
ransomware/laboratorio/arquivos_recuperados/
```

## Testes automatizados

Execute a suíte de testes a partir da raiz do projeto:

```powershell
python -m unittest discover -s ransomware/tests -v
```

Os testes verificam:

- Preservação dos arquivos originais.
- Integridade dos dados recuperados.
- Rejeição de chaves incorretas.
- Bloqueio de arquivos externos ao laboratório.
- Prevenção contra sobrescrita de cópias criptografadas.

## Documentação técnica

A documentação complementar apresenta os detalhes da arquitetura, implementação e medidas de segurança.

| Documento | Conteúdo |
|---|---|
| [Arquitetura](docs/arquitetura.md) | Organização dos componentes e fluxo operacional. |
| [Associação Windows](docs/associacao-windows.md) | Configuração da abertura de arquivos `.encrypted` por duplo clique. |
| [Funcionamento](docs/funcionamento.md) | Procedimentos de execução e recuperação. |
| [Análise técnica](docs/analise-tecnica.md) | Mecanismos criptográficos, integridade e limitações. |
| [Medidas defensivas](docs/medidas-defensivas.md) | Prevenção, detecção, contenção e recuperação contra ransomware. |

## Segurança e limitações

Este módulo foi desenvolvido exclusivamente para fins educacionais e de pesquisa em cibersegurança.

As operações são restritas aos diretórios do laboratório e utilizam cópias de arquivos de teste. Os arquivos originais não são modificados.

A aplicação não realiza execução automática, persistência, ocultação, criptografia irrestrita do sistema ou solicitação real de pagamento.

**Atenção:** a chave Fernet é secreta e indispensável para a recuperação dos arquivos. Ela deve permanecer protegida e não pode ser publicada no repositório.

O laboratório não substitui soluções profissionais de segurança, estratégias de backup ou procedimentos de resposta a incidentes.

## Autor

**Adenilson Pereira**

- GitHub: [github.com/adepereira17](https://github.com/adepereira17)
- LinkedIn: [in/adenilson-pereira](https://www.linkedin.com/in/adenilson-pereira/)