# Associação de arquivos `.encrypted` ao THREATLAB no Windows

## 1. Objetivo

Permitir que arquivos com extensão `.encrypted` sejam abertos diretamente pelo THREATLAB por meio de dois cliques no Explorador de Arquivos do Windows.

## 2. Funcionamento

A associação utiliza o Registro do Windows no escopo do usuário atual (`HKEY_CURRENT_USER`), sem necessidade de privilégios administrativos.

O fluxo de execução é:

1. O usuário abre um arquivo `.encrypted`.
2. O Windows identifica a associação registrada.
3. O Windows executa `abrir_threatlab.bat`, passando o caminho do arquivo selecionado.
4. O inicializador executa o módulo Python.
5. A interface de recuperação é aberta com a identificação do arquivo.

## 3. Implementação

A configuração é realizada pelo script `scripts/associar_threatlab.ps1`.

O script identifica automaticamente a raiz do projeto a partir de sua própria localização e configura:

| Propriedade | Configuração |
|---|---|
| Extensão | `.encrypted` |
| Identificador | `THREATLAB.EncryptedFile` |
| Descrição | Arquivo criptografado - THREATLAB |
| Ícone | Biblioteca de ícones do Windows |
| Inicializador | `abrir_threatlab.bat` |
| Argumento | Caminho do arquivo selecionado (`%1`) |

## 4. Execução

Na raiz do projeto, execute:

```powershell
powershell -ExecutionPolicy Bypass -File ".\scripts\associar_threatlab.ps1"
```

Após a configuração, arquivos `.encrypted` podem ser abertos diretamente pelo Explorador de Arquivos.

A execução do script novamente atualiza a associação existente, sem criar configurações duplicadas.

## 5. Escopo e segurança

- A configuração é realizada exclusivamente no Registro do usuário atual.
- Não são necessárias permissões administrativas.
- O script não modifica arquivos originais.
- A associação não executa criptografia automaticamente.
- A recuperação permanece sujeita às validações implementadas no módulo Ransomware.

## 6. Remoção da associação

Para remover as configurações criadas pelo THREATLAB, execute no PowerShell:

```powershell
Remove-Item "Registry::HKEY_CURRENT_USER\Software\Classes\.encrypted" -Recurse -Force

Remove-Item "Registry::HKEY_CURRENT_USER\Software\Classes\THREATLAB.EncryptedFile" -Recurse -Force
```

**Observação:** a remoção dessas chaves elimina a associação criada pelo THREATLAB, mas não necessariamente restaura uma associação anterior do Windows.