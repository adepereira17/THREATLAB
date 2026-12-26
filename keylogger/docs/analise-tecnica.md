# Análise Técnica do Módulo Keylogger

## 1. Introdução

Keyloggers são mecanismos de monitoramento de entrada que registram eventos relacionados à utilização do teclado.

Esses mecanismos podem ser utilizados em contextos legítimos, como diagnóstico, auditoria e pesquisa de segurança, mas também podem ser empregados em atividades maliciosas para obter informações digitadas por usuários sem seu conhecimento.

O módulo Keylogger do THREATLAB foi desenvolvido para demonstrar conceitos fundamentais dessa tecnologia em um ambiente controlado, permitindo observar a geração, o tratamento, o armazenamento e a consulta de eventos de teclado.

## 2. Conceito de captura de teclado

O registro de eventos de teclado depende da forma como uma aplicação recebe e processa as entradas do usuário.

Em aplicações gráficas, bibliotecas como Tkinter disponibilizam mecanismos de eventos que permitem identificar interações realizadas em componentes específicos da interface.

No THREATLAB, os eventos são recebidos pelas próprias aplicações instrumentadas.

Essa abordagem permite estudar conceitos de monitoramento de entrada sem implementar um mecanismo de captura global do teclado.

### 2.1. Captura delimitada por aplicação

Na captura delimitada, o registro ocorre somente dentro de uma aplicação que possui tratamento explícito dos eventos.

No projeto:

- O Snake Game recebe eventos por meio da janela do jogo.
- O Text Simulator recebe eventos pela área de edição de texto.
- Cada aplicação encaminha os eventos ao componente central de registro.

O escopo da captura é determinado pela própria aplicação e pelos componentes gráficos que recebem os eventos.

### 2.2. Captura global e diferenças arquiteturais

Keyloggers tradicionais podem utilizar mecanismos de captura global para observar eventos de teclado independentemente da aplicação em primeiro plano.

No Windows, mecanismos de baixo nível podem permitir o recebimento de eventos fora do contexto de uma única janela.

Bibliotecas como `pynput` disponibilizam interfaces para trabalhar com eventos de teclado em diferentes sistemas operacionais.

Entretanto, o uso de um listener global apresenta implicações importantes de privacidade e segurança, pois pode expor informações digitadas em aplicações não relacionadas ao laboratório.

Por esse motivo, o THREATLAB utiliza eventos delimitados às suas próprias aplicações instrumentadas.

## 3. Biblioteca pynput e conceitos relacionados

A biblioteca `pynput` oferece recursos para monitoramento e controle de dispositivos de entrada, incluindo teclado e mouse.

Entre seus conceitos estão:

- Listeners: componentes responsáveis por receber eventos.
- Callbacks: funções executadas quando determinados eventos ocorrem.
- Objetos de tecla: representações de teclas convencionais e especiais.
- Eventos de pressionamento e liberação: permitem distinguir diferentes momentos da interação.

O conceito de listener é relevante para compreender como aplicações de monitoramento de teclado podem funcionar.

O projeto, entretanto, não utiliza listeners globais para registrar entradas do sistema operacional. O tratamento dos eventos ocorre diretamente nos componentes Tkinter instrumentados.

## 4. Tratamento dos eventos

Os eventos recebidos pelas aplicações precisam ser interpretados antes do armazenamento.

No Text Simulator, o atributo `keysym` identifica a tecla associada ao evento, enquanto o atributo `char` disponibiliza o caractere correspondente quando aplicável.

O sistema utiliza um mapeamento para padronizar a representação das teclas especiais.

Exemplos:

| Identificação original | Representação registrada |
|---|---|
| `space` | SPACE |
| `Return` | ENTER |
| `BackSpace` | BACKSPACE |
| `Delete` | DELETE |
| `Left` | LEFT |
| `Right` | RIGHT |

Os caracteres imprimíveis são convertidos para letras maiúsculas antes do registro.

Essa padronização facilita a leitura dos arquivos e a análise posterior dos eventos.

## 5. Armazenamento dos registros

Os eventos são armazenados localmente em um arquivo textual.

A implementação utiliza a biblioteca `pathlib` para gerenciamento dos caminhos e operações de arquivo.

A biblioteca `datetime` fornece o horário utilizado na identificação de cada evento.

O formato de armazenamento permite identificar a origem e o conteúdo de cada registro.

Exemplo:

```text
[14:10:01] SOURCE: SNAKE_GAME | KEY: UP
[14:10:02] SOURCE: TEXT_SIMULATOR | KEY: A
```

A gravação ocorre no modo de adição (`append`), preservando os registros existentes.

O modelo textual foi escolhido pela simplicidade, facilidade de inspeção e compatibilidade com ferramentas comuns de análise.

## 6. Análise do EventLogger

O `EventLogger` atua como camada central de persistência dos eventos.

Sua implementação apresenta algumas características importantes:

- Inicialização automática do diretório de armazenamento.
- Criação do arquivo quando inexistente.
- Preservação de registros anteriores.
- Gravação individual dos eventos.
- Identificação explícita da origem.

A separação entre geração e armazenamento reduz a dependência entre as aplicações.

Dessa maneira, novos componentes podem utilizar o mesmo mecanismo de registro sem precisar implementar novamente as operações de arquivo.

## 7. Análise do Log Viewer

O Log Viewer é responsável pela leitura e apresentação dos dados armazenados.

A interface utiliza um componente de texto do Tkinter configurado em modo de leitura.

O conteúdo é carregado a partir do arquivo local, e as origens dos eventos recebem destaques visuais distintos.

A atualização manual permite consultar novos registros sem reiniciar a aplicação.

A quantidade de eventos é calculada a partir das linhas que contêm o identificador `SOURCE:`.

Essa abordagem mantém o visualizador simples e adequado ao formato de registro adotado pelo laboratório.

## 8. Riscos associados a keyloggers

A utilização maliciosa de keyloggers pode representar riscos significativos para a segurança da informação.

Entre os principais riscos estão:

- Exposição de credenciais de autenticação.
- Captura de informações pessoais.
- Comprometimento de contas e serviços.
- Coleta indevida de dados financeiros.
- Violação de privacidade.
- Utilização dos dados capturados em outras atividades maliciosas.

O impacto depende do alcance do monitoramento, das informações acessadas e da forma como os registros são armazenados ou transmitidos.

## 9. Indicadores técnicos de comprometimento

A identificação de comportamentos relacionados a keyloggers pode envolver a análise de diferentes indicadores.

Alguns exemplos incluem:

- Processos desconhecidos com comportamento persistente.
- Aplicações solicitando permissões incompatíveis com sua finalidade.
- Atividades incomuns relacionadas a dispositivos de entrada.
- Arquivos de registro criados em diretórios inesperados.
- Comunicação de rede não autorizada.
- Alterações suspeitas nos mecanismos de inicialização do sistema.

Nenhum indicador isolado confirma necessariamente a presença de um keylogger. A investigação deve considerar o contexto e a correlação entre diferentes evidências.

## 10. Limitações técnicas da implementação

A implementação atual possui limitações intencionais:

- O registro ocorre somente dentro das aplicações instrumentadas.
- O Snake Game registra apenas teclas direcionais válidas.
- O Text Simulator registra eventos recebidos pela sua área de edição.
- O armazenamento é local e textual.
- O Log Viewer realiza atualização manual.
- Não existe monitoramento global do teclado.
- Não existe persistência automática no sistema operacional.
- Não existe transmissão automática dos registros.

Essas características delimitam o escopo do laboratório e permitem concentrar a análise nos mecanismos de geração, tratamento e armazenamento de eventos.

## 11. Conclusão

O módulo demonstra os principais conceitos envolvidos no funcionamento de mecanismos de registro de teclado, desde a recepção dos eventos até sua persistência e visualização.

A separação entre aplicações instrumentadas, componente central de armazenamento e visualizador permite compreender a arquitetura de soluções desse tipo.

Além da implementação prática, o estudo evidencia os riscos associados ao monitoramento indevido de entradas e a importância de mecanismos de proteção, autorização e controle de acesso.