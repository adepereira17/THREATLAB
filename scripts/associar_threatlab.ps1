
# ============================================================
# THREATLAB - Associação de arquivos .encrypted ao Windows
# ============================================================

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "THREATLAB - Configuração de associação" -ForegroundColor Cyan
Write-Host "============================================"

try {

    # Identifica a raiz do projeto a partir da pasta scripts
    $projeto = Split-Path -Parent $PSScriptRoot

    # Localiza o inicializador
    $bat = Join-Path $projeto "abrir_threatlab.bat"

    # Valida a existência do inicializador
    if (-not (Test-Path -LiteralPath $bat -PathType Leaf)) {
        throw "Arquivo abrir_threatlab.bat não encontrado em: $projeto"
    }

    # Identificador do tipo de arquivo
    $tipo = "THREATLAB.EncryptedFile"

    # Caminhos das chaves do Registro
    $extensao = "Registry::HKEY_CURRENT_USER\Software\Classes\.encrypted"
    $classe = "Registry::HKEY_CURRENT_USER\Software\Classes\$tipo"
    $icone = "$classe\DefaultIcon"
    $comando = "$classe\shell\open\command"

    # Cria a associação da extensão
    New-Item -Path $extensao -Force | Out-Null
    Set-Item -Path $extensao -Value $tipo

    # Define a identificação do arquivo
    New-Item -Path $classe -Force | Out-Null
    Set-Item -Path $classe -Value "Arquivo criptografado - THREATLAB"

    # Define o ícone
    New-Item -Path $icone -Force | Out-Null
    Set-Item -Path $icone -Value "$env:SystemRoot\System32\shell32.dll,48"

    # Define o comando de abertura
    New-Item -Path $comando -Force | Out-Null

    $linhaComando = '"' + $bat + '" "%1"'

    Set-Item -Path $comando -Value $linhaComando

    # Confirma a configuração
    Write-Host ""
    Write-Host "ASSOCIAÇÃO CONFIGURADA COM SUCESSO!" -ForegroundColor Green

    Write-Host ""
    Write-Host "Extensão: .encrypted"
    Write-Host "Identificador: $tipo"
    Write-Host "Inicializador: $bat"
    Write-Host "Comando: $linhaComando"

    Write-Host ""
    Write-Host "Agora você pode abrir arquivos .encrypted com dois cliques." -ForegroundColor Green

}
catch {

    Write-Host ""
    Write-Host "ERRO NA CONFIGURAÇÃO!" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Yellow

    exit 1
}

Write-Host ""
