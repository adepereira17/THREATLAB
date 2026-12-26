# Arquitetura do módulo Ransomware

## 1. Visão geral

O módulo Ransomware do THREATLAB foi desenvolvido em Python para demonstrar, em ambiente controlado, os mecanismos de criptografia de arquivos, validação de chaves e recuperação de dados.

A arquitetura foi organizada em componentes independentes, separando configurações, operações criptográficas, interface gráfica, execução e testes automatizados.

O projeto utiliza a biblioteca Cryptography, com o mecanismo Fernet, para garantir confidencialidade e integridade dos dados criptografados.

## 2. Estrutura do módulo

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

## 3. Componentes e responsabilidades

### 3.1 Configuração (`config.py`)

Centraliza os caminhos utilizados pelo módulo, incluindo:

- Diretório dos arquivos originais.
- Diretório dos arquivos criptografados.
- Diretório dos arquivos recuperados.
- Diretório de armazenamento da chave.
- Caminho do arquivo de chave Fernet.

Essa centralização evita a duplicação de caminhos e facilita a manutenção da estrutura.

### 3.2 Criptografia (`encryption.py`)

Responsável pelas operações de criptografia.

Principais responsabilidades:

- Gerar uma chave Fernet.
- Armazenar a chave no laboratório.
- Validar a localização do arquivo de origem.
- Criptografar o conteúdo do arquivo.
- Criar uma cópia criptografada com a extensão `.encrypted`.

Os arquivos originais são preservados durante a operação.

### 3.3 Descriptografia (`decryption.py`)

Responsável pela recuperação dos arquivos.

Principais responsabilidades:

- Validar a localização do arquivo criptografado.
- Verificar a extensão do arquivo.
- Validar a chave fornecida.
- Descriptografar o conteúdo.
- Armazenar o arquivo recuperado em diretório separado.
- Impedir a sobrescrita de arquivos recuperados.

### 3.4 Executor (`executor.py`)

Coordena a execução da simulação de criptografia.

Localiza os arquivos de teste, gera a chave quando necessário e aciona as funções de criptografia para cada arquivo encontrado.

### 3.5 Interface gráfica (`interface.py`)

Implementada com Tkinter, apresenta uma interface de recuperação inspirada visualmente em telas de ransomware.

A interface disponibiliza:

- Identificação do arquivo selecionado.
- Informações sobre o mecanismo criptográfico.
- Campo para inserção da chave de recuperação.
- Ação de descriptografia.
- Mensagens de sucesso e falha.

A interface representa uma simulação educacional, sem solicitação real de pagamento.

### 3.6 Inicializador (`main.py`)

Recebe o caminho do arquivo criptografado por argumento e inicia a interface gráfica correspondente.

### 3.7 Testes automatizados (`test_encryption.py`)

Utiliza a biblioteca `unittest` para verificar o comportamento das operações criptográficas, integridade dos dados e tratamento de situações inválidas.

## 4. Fluxo operacional

O funcionamento do módulo está dividido em duas etapas principais.

### 4.1 Criptografia

1. Os arquivos de teste são armazenados em `arquivos_originais`.
2. O executor identifica os arquivos disponíveis.
3. Uma chave Fernet é gerada e armazenada.
4. Cada arquivo é lido e criptografado.
5. Uma cópia criptografada é criada em `arquivos_criptografados`.
6. Os arquivos originais permanecem preservados.

### 4.2 Recuperação

1. O usuário seleciona um arquivo `.encrypted`.
2. O Windows encaminha o arquivo ao inicializador do THREATLAB.
3. O módulo Python recebe o caminho do arquivo.
4. A interface gráfica apresenta as informações do arquivo.
5. O usuário fornece a chave de recuperação.
6. O mecanismo Fernet valida a chave e a autenticidade dos dados.
7. O conteúdo original é recuperado em `arquivos_recuperados`.
8. A interface informa o resultado da operação.

## 5. Tecnologia criptográfica

O módulo utiliza Fernet, disponibilizado pela biblioteca Python Cryptography.

O mecanismo utiliza:

- AES-128-CBC para criptografia simétrica.
- HMAC-SHA256 para autenticação e integridade.
- Vetor de inicialização (IV) aleatório.
- Chave de 256 bits, dividida internamente entre as funções de criptografia e autenticação.

O Fernet fornece proteção contra alterações não autorizadas no conteúdo criptografado. Uma chave inválida ou um token adulterado impede a recuperação.

## 6. Decisões arquiteturais e segurança

O desenvolvimento adotou algumas decisões para manter o laboratório isolado e previsível:

- Separação entre arquivos originais, criptografados e recuperados.
- Preservação dos arquivos originais.
- Restrição das operações aos diretórios do laboratório.
- Proteção contra sobrescrita de arquivos existentes.
- Utilização de chave criptográfica armazenada separadamente.
- Ausência de execução automática de criptografia sobre arquivos do sistema.
- Ausência de persistência ou execução furtiva.

A interface gráfica é acionada mediante seleção explícita de um arquivo pelo usuário.

## 7. Considerações finais

A arquitetura modular permite compreender as etapas de uma operação de ransomware sem comprometer arquivos pessoais ou o sistema operacional.

A separação de responsabilidades também facilita a manutenção, a execução de testes e a evolução futura do THREATLAB.
