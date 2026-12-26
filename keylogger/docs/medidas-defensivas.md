# Medidas Defensivas

## 1. Objetivo

Este documento apresenta medidas de prevenção, identificação e resposta a ameaças relacionadas a keyloggers.

O objetivo é demonstrar como práticas de segurança em camadas podem reduzir os riscos de captura não autorizada de informações digitadas, especialmente credenciais, dados pessoais e informações corporativas.

## 2. Prevenção

### 2.1 Proteção de endpoints

Manter soluções de segurança atualizadas, como antivírus e ferramentas de proteção de endpoint, ajuda a identificar atividades suspeitas e possíveis ameaças.

Recomendações:

- Manter a proteção em tempo real habilitada.
- Atualizar regularmente as assinaturas e os mecanismos de detecção.
- Realizar verificações periódicas no sistema.
- Investigar alertas relacionados a processos desconhecidos ou comportamentos incomuns.

### 2.2 Atualizações de segurança

Manter o sistema operacional, aplicativos e bibliotecas atualizados reduz a exposição a vulnerabilidades conhecidas.

Aplicações desatualizadas podem permitir a execução de códigos maliciosos ou facilitar o comprometimento do ambiente.

### 2.3 Princípio do menor privilégio

Aplicações e usuários devem possuir somente as permissões necessárias para suas atividades.

Evitar a execução de programas com privilégios administrativos desnecessários reduz o impacto potencial de um comprometimento.

### 2.4 Origem dos programas

Aplicações devem ser obtidas preferencialmente de fontes oficiais e confiáveis.

Arquivos executáveis desconhecidos, anexos inesperados e programas distribuídos por canais não verificados devem ser tratados com cautela.

## 3. Identificação de atividades suspeitas

A identificação de um possível keylogger exige a análise conjunta de diferentes indicadores.

Alguns comportamentos que merecem investigação incluem:

- Processos desconhecidos em execução.
- Aplicações solicitando permissões incompatíveis com sua finalidade.
- Programas utilizando mecanismos de captura de teclado sem justificativa funcional.
- Arquivos de registro criados em diretórios inesperados.
- Comunicação de rede incomum associada a processos desconhecidos.
- Alterações não autorizadas nas configurações de inicialização do sistema.

Um indicador isolado não confirma a presença de um keylogger. A investigação deve considerar o contexto, a origem do processo e seu comportamento.

## 4. Monitoramento e auditoria

O monitoramento contínuo contribui para identificar comportamentos incompatíveis com o funcionamento esperado do ambiente.

Entre as práticas recomendadas estão:

- Revisar processos em execução.
- Verificar programas configurados para iniciar com o sistema.
- Acompanhar alterações em arquivos e diretórios sensíveis.
- Analisar eventos registrados pelo sistema operacional.
- Investigar solicitações incomuns de permissões.
- Correlacionar alertas de segurança com atividades dos processos envolvidos.

Em ambientes corporativos, soluções de EDR e ferramentas de gerenciamento de eventos de segurança (SIEM) podem auxiliar na correlação e investigação de atividades suspeitas.

## 5. Proteção de credenciais

Como keyloggers podem capturar informações digitadas, a proteção de credenciais deve ser tratada como uma camada adicional de segurança.

Recomendações:

- Utilizar senhas exclusivas para cada serviço.
- Adotar autenticação multifator sempre que disponível.
- Utilizar gerenciadores de senhas confiáveis.
- Evitar inserir credenciais em dispositivos não confiáveis.
- Não armazenar senhas em arquivos de texto sem proteção.

A autenticação multifator reduz o impacto de uma senha comprometida, embora não elimine todos os riscos de captura de informações.

## 6. Resposta a incidentes

Ao identificar indícios consistentes de captura não autorizada de teclado, recomenda-se:

1. Isolar o dispositivo da rede quando houver suspeita de comprometimento ativo.
2. Registrar os indicadores observados, preservando evidências relevantes.
3. Identificar processos, arquivos e alterações relacionados à atividade suspeita.
4. Realizar uma análise técnica do ambiente.
5. Remover a ameaça por meio de procedimentos confiáveis de recuperação.
6. Alterar credenciais potencialmente comprometidas a partir de um dispositivo seguro.
7. Revisar acessos e sessões ativas dos serviços envolvidos.
8. Documentar o incidente e aplicar medidas para evitar recorrências.

Em ambientes corporativos, a resposta deve seguir os procedimentos internos de segurança e envolver a equipe responsável pela gestão de incidentes.

## 7. Defesa em camadas

Nenhuma medida isolada garante proteção completa contra keyloggers.

Uma estratégia eficiente combina diferentes controles:

| Camada | Medida |
|---|---|
| Prevenção | Atualizações e instalação de softwares confiáveis |
| Controle de acesso | Princípio do menor privilégio |
| Proteção | Antivírus e soluções EDR |
| Monitoramento | Análise de processos e eventos |
| Credenciais | Senhas exclusivas e autenticação multifator |
| Recuperação | Resposta a incidentes e restauração segura |

A combinação dessas práticas aumenta a capacidade de prevenir, identificar e responder a ameaças.

## 8. Aplicação no THREATLAB

O módulo Keylogger do THREATLAB permite observar, em ambiente controlado, como eventos de teclado podem ser registrados e armazenados por uma aplicação.

A implementação utiliza duas aplicações instrumentadas:

- **Snake Game:** registra os eventos de teclado utilizados durante a interação com o jogo.
- **Text Simulator:** registra os eventos digitados diretamente em sua área de edição.

Os registros são armazenados localmente e podem ser consultados pelo Log Viewer.

Essa implementação permite estudar aspectos importantes de segurança, como:

- Captura e tratamento de eventos de teclado.
- Armazenamento de registros.
- Identificação da origem dos eventos.
- Exposição potencial de informações digitadas.
- Importância do controle de permissões e do monitoramento de aplicações.

O módulo não implementa mecanismos de detecção automática de keyloggers. As medidas apresentadas neste documento são recomendações defensivas aplicáveis a ambientes computacionais.

## 9. Considerações finais

Keyloggers representam um risco relevante à confidencialidade das informações, especialmente quando utilizados para capturar credenciais e dados pessoais sem autorização.

A prevenção depende de uma combinação de controles técnicos, atualização contínua, gerenciamento adequado de permissões, monitoramento e conscientização dos usuários.

O estudo realizado no THREATLAB demonstra o funcionamento do registro de eventos de teclado em aplicações instrumentadas e contribui para compreender os riscos associados a essa categoria de ameaça e as medidas necessárias para sua mitigação.