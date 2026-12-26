# Medidas defensivas contra Ransomware

## 1. Introdução

O ransomware é uma ameaça digital que pode comprometer a disponibilidade de arquivos e sistemas por meio da criptografia não autorizada de dados.

Além dos impactos técnicos, incidentes desse tipo podem provocar interrupções operacionais, prejuízos financeiros, exposição de informações e perda de dados importantes.

A proteção contra ransomware exige uma abordagem em camadas, combinando medidas preventivas, mecanismos de detecção, procedimentos de resposta e estratégias de recuperação.

Nenhuma ferramenta isolada garante proteção completa.

## 2. Prevenção

As medidas preventivas buscam reduzir as possibilidades de comprometimento do ambiente e limitar os danos caso uma ameaça consiga ultrapassar as primeiras barreiras de segurança.

### 2.1 Backups regulares

Manter cópias de segurança atualizadas é uma das medidas mais importantes contra ransomware.

Boas práticas incluem:

- Realizar backups periódicos de arquivos e sistemas.
- Manter cópias desconectadas da rede ou protegidas contra alterações.
- Utilizar armazenamento imutável quando disponível.
- Manter cópias em locais distintos.
- Testar periodicamente os procedimentos de restauração.
- Proteger os backups com credenciais e permissões independentes.

A existência de backups não é suficiente. É necessário verificar se os dados podem ser efetivamente recuperados.

### 2.2 Atualização de sistemas

Sistemas operacionais, aplicações e serviços devem receber atualizações de segurança regularmente.

A correção de vulnerabilidades reduz oportunidades de exploração por agentes maliciosos.

Recomendações:

- Manter sistemas operacionais atualizados.
- Atualizar aplicações e componentes utilizados.
- Remover softwares sem suporte.
- Acompanhar alertas e vulnerabilidades relevantes.
- Estabelecer um processo de gerenciamento de atualizações.

### 2.3 Controle de acesso

A utilização de privilégios excessivos pode ampliar o impacto de um incidente.

É recomendável:

- Aplicar o princípio do menor privilégio.
- Utilizar contas administrativas somente quando necessário.
- Separar contas de uso cotidiano e administração.
- Adotar autenticação multifator (MFA).
- Revisar periodicamente permissões de usuários e serviços.
- Restringir o acesso aos compartilhamentos de rede.

### 2.4 Proteção de endpoints

Soluções de segurança para endpoints ajudam a identificar e bloquear atividades suspeitas.

Entre os recursos importantes estão:

- Antivírus e ferramentas EDR.
- Proteção em tempo real.
- Análise comportamental.
- Bloqueio de aplicações não autorizadas.
- Monitoramento de alterações em arquivos.
- Proteção contra execução de conteúdo malicioso.

Essas ferramentas devem ser mantidas atualizadas e configuradas adequadamente. Entretanto, não eliminam todos os riscos.

### 2.5 Segmentação de rede

A segmentação reduz a comunicação desnecessária entre diferentes partes da infraestrutura.

Essa prática pode limitar a propagação de ameaças entre estações de trabalho, servidores e outros ativos.

Também é importante restringir o acesso remoto, revisar regras de firewall e desabilitar serviços que não sejam necessários.

### 2.6 Conscientização dos usuários

O comportamento dos usuários também influencia a segurança do ambiente.

Treinamentos periódicos devem abordar:

- Identificação de mensagens suspeitas.
- Cuidados com anexos e links desconhecidos.
- Verificação da origem de arquivos recebidos.
- Proteção de credenciais.
- Comunicação rápida de atividades incomuns.

## 3. Detecção

A detecção antecipada pode reduzir o impacto de um incidente.

O monitoramento deve considerar comportamentos que possam indicar atividade de criptografia não autorizada ou comprometimento do ambiente.

### 3.1 Comportamentos suspeitos

Alguns indicadores que merecem investigação incluem:

- Alterações em grande quantidade de arquivos em curto intervalo.
- Aumento incomum de operações de leitura e escrita.
- Criação de arquivos com extensões desconhecidas.
- Tentativas de acesso a diretórios e compartilhamentos sem autorização.
- Desativação inesperada de ferramentas de segurança.
- Atividades incomuns em contas administrativas.
- Alterações não autorizadas em mecanismos de backup.

Um único indicador não confirma necessariamente um ataque. A análise deve considerar o contexto e outros eventos registrados.

### 3.2 Monitoramento e registros

Os registros de segurança ajudam a reconstruir eventos e identificar atividades suspeitas.

É recomendável monitorar:

- Eventos de autenticação.
- Alterações em arquivos e diretórios críticos.
- Atividades administrativas.
- Eventos de antivírus e EDR.
- Conexões de rede.
- Acesso a servidores e compartilhamentos.

Quando disponível, a centralização dos logs facilita a correlação de eventos e a investigação de incidentes.

## 4. Contenção e resposta a incidentes

Ao identificar sinais consistentes de comprometimento, a organização deve seguir um procedimento de resposta previamente definido.

### 4.1 Isolamento do ambiente

O primeiro objetivo é reduzir a possibilidade de propagação.

Medidas possíveis:

- Isolar o equipamento comprometido da rede.
- Desconectar compartilhamentos afetados quando necessário.
- Restringir acessos suspeitos.
- Evitar a utilização de dispositivos comprometidos para acessar outros sistemas.
- Acionar a equipe responsável pela segurança da informação.

O isolamento deve considerar os procedimentos de resposta da organização, evitando ações precipitadas que possam comprometer evidências.

### 4.2 Preservação de evidências

Durante a investigação, é importante preservar informações que ajudem a compreender o incidente.

Exemplos:

- Logs do sistema operacional.
- Alertas de antivírus e EDR.
- Registros de autenticação.
- Arquivos suspeitos.
- Horários e descrição dos eventos observados.
- Informações sobre os equipamentos afetados.

A coleta e o armazenamento devem seguir procedimentos adequados de preservação de evidências.

### 4.3 Comunicação e investigação

O incidente deve ser comunicado às equipes responsáveis, seguindo o plano de resposta da organização.

A investigação deve procurar identificar:

- Sistemas afetados.
- Possível origem do comprometimento.
- Contas e credenciais envolvidas.
- Extensão do impacto.
- Existência de cópias de segurança comprometidas.
- Possível exposição de informações.

A análise deve orientar as ações de contenção e recuperação.

## 5. Recuperação

A recuperação deve ocorrer somente após a avaliação do ambiente e a remoção da causa do comprometimento.

### 5.1 Restauração de backups

Os dados devem ser restaurados a partir de cópias verificadas e consideradas confiáveis.

Boas práticas:

- Confirmar a integridade dos backups.
- Verificar se as cópias não foram comprometidas.
- Priorizar sistemas e serviços essenciais.
- Restaurar em ambiente controlado.
- Validar aplicações e dados após a recuperação.

### 5.2 Reestabelecimento seguro

Antes de devolver os sistemas à operação normal, é importante:

- Corrigir vulnerabilidades identificadas.
- Remover componentes maliciosos.
- Atualizar sistemas e aplicações.
- Redefinir credenciais comprometidas.
- Revisar permissões de acesso.
- Reforçar mecanismos de monitoramento.
- Validar o funcionamento dos serviços.

A simples recuperação dos arquivos não garante que o ambiente esteja seguro.

### 5.3 Avaliação pós-incidente

Após a recuperação, deve ser realizada uma análise para identificar falhas e oportunidades de melhoria.

Essa avaliação pode resultar em:

- Atualização dos procedimentos de segurança.
- Revisão das políticas de backup.
- Melhoria das regras de monitoramento.
- Treinamento adicional dos usuários.
- Revisão dos controles de acesso.
- Atualização do plano de resposta a incidentes.

## 6. Relação com o THREATLAB

O módulo Ransomware do THREATLAB permite observar, em ambiente controlado, alguns aspectos técnicos relacionados a esse tipo de ameaça.

Durante os experimentos, são demonstrados:

| Comportamento observado | Relação com a defesa |
|---|---|
| Criptografia de arquivos | Reforça a importância de backups independentes. |
| Geração e armazenamento de chave | Demonstra a necessidade de proteger segredos criptográficos. |
| Validação de chave | Evidencia a importância do gerenciamento de chaves. |
| Preservação dos originais | Permite comparar o impacto de uma operação sobre os dados. |
| Verificação de integridade | Demonstra como validar a recuperação dos arquivos. |
| Restrição de diretórios | Exemplifica a aplicação de controles de escopo e acesso. |

O laboratório não substitui ferramentas profissionais de segurança, mas permite estudar conceitos técnicos e compreender a importância de medidas defensivas.

## 7. Conclusão

A proteção contra ransomware depende da combinação de diferentes controles de segurança.

Backups confiáveis, atualização de sistemas, controle de privilégios, proteção de endpoints, segmentação de rede e conscientização dos usuários reduzem a exposição e ajudam a limitar os impactos.

Da mesma forma, mecanismos de monitoramento, procedimentos de resposta e estratégias de recuperação são fundamentais para lidar com incidentes.

O estudo realizado no THREATLAB demonstra que a criptografia é apenas uma parte do problema. A segurança também depende da proteção dos ambientes, do gerenciamento adequado de chaves e da capacidade de recuperar os dados de maneira confiável.