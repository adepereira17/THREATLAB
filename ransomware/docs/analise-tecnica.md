# Análise técnica do módulo Ransomware

## 1. Visão geral

O módulo Ransomware do THREATLAB utiliza criptografia simétrica para demonstrar como arquivos podem ter seu conteúdo protegido por uma chave criptográfica e posteriormente recuperado mediante a apresentação da chave correspondente.

A implementação utiliza a biblioteca Python Cryptography, por meio do mecanismo Fernet.

A análise considera os algoritmos empregados, o gerenciamento da chave, a integridade dos dados, o comportamento da aplicação e as limitações da solução.

## 2. Mecanismo criptográfico: Fernet

O Fernet é um mecanismo de criptografia simétrica autenticada, disponibilizado pela biblioteca Cryptography.

Ele combina criptografia e autenticação para proteger o conteúdo dos dados.

Sua composição utiliza:

| Componente | Finalidade |
|---|---|
| AES-128-CBC | Criptografia simétrica do conteúdo. |
| HMAC-SHA256 | Autenticação e verificação de integridade. |
| IV aleatório | Introduz aleatoriedade ao processo de criptografia. |
| Base64 URL-safe | Representação do token em formato textual compatível com URLs. |

A chave Fernet possui 256 bits no total, divididos internamente em duas partes de 128 bits:

- Chave de criptografia, utilizada pelo AES.
- Chave de autenticação, utilizada pelo HMAC.

Essa separação permite que o mecanismo proteja tanto a confidencialidade quanto a integridade dos dados.

## 3. Processo de criptografia

Durante a criptografia, o módulo executa as seguintes operações:

1. Lê o conteúdo do arquivo original.
2. Recebe a chave Fernet previamente gerada.
3. Cria um vetor de inicialização (IV) aleatório.
4. Aplica AES-128 no modo CBC ao conteúdo.
5. Calcula um código de autenticação HMAC-SHA256.
6. Organiza os dados em um token Fernet.
7. Codifica o resultado em Base64 URL-safe.
8. Grava o conteúdo criptografado em um novo arquivo.

O resultado é armazenado com a extensão `.encrypted`.

O arquivo original permanece intacto, pois a implementação trabalha com uma cópia criptografada.

## 4. Processo de descriptografia

A recuperação utiliza a mesma chave empregada na criptografia.

O mecanismo Fernet realiza a validação do token antes de disponibilizar o conteúdo descriptografado.

As etapas principais são:

1. Leitura do arquivo criptografado.
2. Recebimento da chave fornecida pelo usuário.
3. Validação da autenticação do token.
4. Verificação da integridade dos dados.
5. Descriptografia do conteúdo.
6. Gravação do arquivo recuperado em diretório separado.

Caso a chave esteja incorreta ou o conteúdo tenha sido adulterado, o mecanismo rejeita a operação.

A aplicação trata essa situação e informa que a chave é incorreta ou que o arquivo é inválido.

## 5. Autenticação e integridade

Um aspecto importante do Fernet é que ele não realiza apenas a transformação do conteúdo original em dados ilegíveis.

O mecanismo também utiliza HMAC-SHA256 para verificar a autenticidade e a integridade do token.

Isso significa que alterações no conteúdo criptografado são identificadas durante a validação.

É importante distinguir esse mecanismo de uma assinatura digital:

- O HMAC utiliza uma chave secreta compartilhada.
- Uma assinatura digital utiliza um par de chaves, pública e privada.
- O HMAC permite verificar a autenticidade dos dados, mas não oferece não repúdio como uma assinatura digital.

Portanto, no THREATLAB, a chave Fernet é uma chave secreta simétrica e não uma chave pública.

## 6. Gerenciamento e proteção da chave

A chave é gerada por meio de `Fernet.generate_key()` e armazenada no diretório:

```text
ransomware/laboratorio/chaves/chave.key
```

A implementação impede a criação de uma nova chave quando já existe um arquivo de chave no caminho configurado.

Essa decisão evita a substituição acidental da chave utilizada anteriormente.

Entretanto, o armazenamento local da chave representa uma limitação importante: a criptografia dos arquivos não protege automaticamente a própria chave armazenada em disco.

Se uma pessoa não autorizada obtiver acesso à chave, poderá utilizá-la para recuperar os arquivos criptografados correspondentes.

Da mesma forma, a perda da chave impede a recuperação dos dados.

Por esse motivo, a chave não deve ser publicada no repositório GitHub. O arquivo deve permanecer restrito ao ambiente local do laboratório.

## 7. Validações e controles implementados

O módulo incorpora controles para limitar as operações aos arquivos preparados para a simulação.

| Controle | Comportamento |
|---|---|
| Validação do diretório de origem | Rejeita arquivos fora do laboratório. |
| Validação do diretório criptografado | Impede a recuperação de arquivos externos. |
| Validação da extensão | Aceita somente arquivos com extensão `.encrypted`. |
| Verificação da existência do arquivo | Rejeita caminhos inexistentes. |
| Proteção contra sobrescrita | Impede substituir arquivos criptografados ou recuperados existentes. |
| Validação da chave | Rejeita chaves incorretas ou tokens inválidos. |
| Preservação dos originais | Mantém os arquivos de teste sem alterações. |

Esses controles ajudam a manter o escopo da simulação restrito e previsível.

## 8. Testes de integridade

A integridade dos arquivos foi validada por meio do algoritmo SHA-256.

Nos testes automatizados, o hash do arquivo original é calculado antes da criptografia e comparado ao hash do arquivo recuperado.

A igualdade dos resultados demonstra que o conteúdo foi recuperado sem alterações.

A suíte automatizada também verifica:

- Preservação do arquivo original.
- Recuperação com a chave correta.
- Rejeição de chave incorreta.
- Rejeição de arquivos externos ao laboratório.
- Prevenção contra sobrescrita de cópias criptografadas.

## 9. Limitações técnicas

Apesar de utilizar mecanismos criptográficos consolidados, o módulo possui limitações próprias de uma implementação educacional.

### 9.1 Armazenamento da chave

A chave permanece armazenada localmente em arquivo. Não há integração com cofres de segredos, módulos de segurança de hardware ou serviços especializados de gerenciamento de chaves.

### 9.2 Escopo dos arquivos

A aplicação trabalha somente com arquivos diretamente preparados no diretório de originais. Não realiza varredura irrestrita do sistema de arquivos.

### 9.3 Integridade do ambiente

A proteção depende também das permissões de acesso ao diretório do laboratório e ao arquivo de chave. O código não substitui os controles de segurança do sistema operacional.

### 9.4 Limites do mecanismo

O Fernet oferece criptografia e autenticação dos dados, mas não protege contra perda da chave, comprometimento do ambiente ou acesso indevido à chave armazenada.

Também não substitui uma estratégia de backup independente.

### 9.5 Natureza da simulação

O THREATLAB não implementa um ransomware operacional. O módulo demonstra conceitos de criptografia, autenticação, recuperação de dados e controles de segurança em ambiente controlado.

## 10. Conclusão

A implementação demonstra como a criptografia simétrica pode ser utilizada para proteger arquivos e como a autenticação permite identificar alterações nos dados criptografados.

O uso do Fernet simplifica a aplicação de mecanismos criptográficos consolidados, reduzindo a necessidade de implementar diretamente algoritmos de baixo nível.

Os testes automatizados reforçam a confiabilidade do comportamento esperado, especialmente quanto à preservação dos originais, à integridade dos dados recuperados e à rejeição de operações inválidas.

O estudo também evidencia que a segurança de uma solução criptográfica depende não apenas do algoritmo utilizado, mas também do gerenciamento adequado das chaves, das permissões de acesso e dos mecanismos de recuperação.