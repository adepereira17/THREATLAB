# Funcionamento do módulo Ransomware

## 1. Objetivo

Este documento apresenta os procedimentos para executar e validar o módulo Ransomware do THREATLAB.

O laboratório permite observar o processo de criptografia de arquivos, a geração de uma chave Fernet e a recuperação dos dados por meio de uma interface gráfica.

Todas as operações são realizadas em diretórios específicos do projeto. Os arquivos originais são preservados, e as cópias recuperadas são armazenadas separadamente.

## 2. Pré-requisitos

Para executar o módulo, são necessários:

- Python instalado.
- Biblioteca `cryptography`.
- Sistema operacional Windows para utilização da associação de arquivos `.encrypted`.
- Estrutura do laboratório criada conforme a arquitetura do módulo.

Instale a dependência com:

```powershell
python -m pip install cryptography
```

## 3. Preparação do laboratório

Antes de executar a simulação, adicione arquivos de teste ao diretório:

```text
ransomware/laboratorio/arquivos_originais/
```

Podem ser utilizados arquivos de texto, documentos e outros formatos não sensíveis.

A estrutura de armazenamento utilizada é:

| Diretório | Finalidade |
|---|---|
| `arquivos_originais/` | Armazena os arquivos de teste originais. |
| `arquivos_criptografados/` | Recebe as cópias criptografadas. |
| `arquivos_recuperados/` | Recebe os arquivos recuperados. |
| `chaves/` | Armazena a chave Fernet utilizada na simulação. |

**Importante:** utilize somente arquivos preparados para o laboratório. Não utilize documentos pessoais ou arquivos importantes.

## 4. Execução da criptografia

Na raiz do projeto THREATLAB, execute:

```powershell
python -m ransomware.src.executor
```

O executor realiza as seguintes operações:

1. Verifica a existência de arquivos no diretório de originais.
2. Verifica se já existe uma chave de criptografia.
3. Gera uma chave Fernet.
4. Criptografa cada arquivo de teste.
5. Salva as cópias com a extensão `.encrypted`.

Os arquivos originais não são modificados.

Ao final, o terminal apresenta o resultado da operação e informa a quantidade de arquivos processados.

### 4.1 Armazenamento da chave

A chave gerada é armazenada em:

```text
ransomware/laboratorio/chaves/chave.key
```

Essa chave é necessária para recuperar os arquivos.

Ela deve ser mantida em segurança e não deve ser publicada no repositório. A perda da chave impede a recuperação dos arquivos criptografados correspondentes.

### 4.2 Comportamento em novas execuções

O executor não gera uma nova chave quando já existe uma chave armazenada.

Essa validação evita a substituição acidental da chave utilizada na criptografia anterior.

Arquivos criptografados existentes também não são sobrescritos.

## 5. Abertura da interface de recuperação

Após a criptografia, os arquivos gerados podem ser abertos pela interface gráfica.

### 5.1 Abertura pelo Windows

Com a associação da extensão `.encrypted` configurada, basta dar dois cliques sobre um arquivo criptografado.

O Windows encaminha o arquivo ao inicializador `abrir_threatlab.bat`, que executa o módulo Python e apresenta a interface de recuperação.

A configuração dessa associação está documentada em `associacao-windows.md`.

### 5.2 Abertura pelo terminal

Também é possível iniciar a interface diretamente pela raiz do projeto:

```powershell
python -m ransomware.src.main "ransomware/laboratorio/arquivos_criptografados/documento.txt.encrypted"
```

Substitua o nome do arquivo pelo arquivo criptografado existente no laboratório.

## 6. Recuperação dos arquivos

Na interface gráfica, o usuário encontra:

- Identificação do arquivo criptografado.
- Informação sobre o mecanismo criptográfico utilizado.
- Campo para inserir a chave de recuperação.
- Botão para iniciar a descriptografia.

Para realizar a recuperação:

1. Abra um arquivo `.encrypted`.
2. Localize a chave armazenada em `ransomware/laboratorio/chaves/chave.key`.
3. Insira o conteúdo da chave no campo correspondente.
4. Clique em **DESCRIPTOGRAFAR ARQUIVO**.
5. Aguarde a mensagem de confirmação.

Quando a chave estiver correta e o arquivo for válido, o conteúdo recuperado será salvo em:

```text
ransomware/laboratorio/arquivos_recuperados/
```

O arquivo criptografado e o original permanecem preservados.

## 7. Validação dos resultados

A validação do módulo considera diferentes cenários:

| Cenário | Resultado esperado |
|---|---|
| Criptografia com arquivo válido | Criação de uma cópia `.encrypted`. |
| Arquivo original após criptografia | Conteúdo preservado. |
| Recuperação com chave correta | Arquivo recuperado com conteúdo íntegro. |
| Recuperação com chave incorreta | Operação rejeitada. |
| Arquivo fora do diretório permitido | Operação rejeitada. |
| Tentativa de sobrescrita | Operação rejeitada. |

A integridade dos arquivos foi verificada por meio de hash SHA-256 nos testes automatizados.

## 8. Testes automatizados

Os testes utilizam a biblioteca `unittest` e podem ser executados a partir da raiz do projeto:

```powershell
python -m unittest discover -s ransomware/tests -v
```

A suíte verifica:

- Preservação dos arquivos originais.
- Integridade dos dados após a recuperação.
- Rejeição de chaves incorretas.
- Bloqueio de arquivos externos ao laboratório.
- Prevenção contra sobrescrita de cópias criptografadas.

## 9. Evidências de execução

As evidências visuais do módulo estão armazenadas em:

```text
ransomware/evidencias/
```

Elas demonstram os resultados dos testes automatizados, a apresentação da interface gráfica e a recuperação de arquivos.

## 10. Limitações e cuidados

O módulo foi desenvolvido exclusivamente para fins educacionais e de análise técnica.

Seu funcionamento é restrito aos diretórios definidos no laboratório. Não há criptografia de arquivos pessoais, execução automática sobre o sistema, persistência ou solicitação real de pagamento.

A chave Fernet é indispensável para a recuperação e deve ser protegida. O ambiente deve ser mantido isolado e utilizado somente com arquivos de teste.