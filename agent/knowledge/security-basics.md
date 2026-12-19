# Segurança básica para o DIO Agent

Contexto para o agente conversar sobre segurança com propriedade, sem alarmismo e sem incentivar ataque. Complementa `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade** é a fraqueza no sistema: uma consulta SQL montada por concatenação, uma senha em texto puro, um servidor sem atualização.
- **Ameaça** é quem ou o que pode explorar a fraqueza: um atacante, um malware, um funcionário desatento, um desastre natural.
- **Risco** é a combinação das duas coisas com a probabilidade e o impacto: `risco ≈ probabilidade × impacto`. Sem ameaça, uma vulnerabilidade é só um defeito; sem vulnerabilidade, a ameaça não tem por onde entrar.

## Tríade CIA

- **Confidencialidade**: só quem tem direito vê o dado (criptografia, controle de acesso, segredo fora do código).
- **Integridade**: o dado não muda sem autorização (validação, permissões, logs de auditoria, backup verificado).
- **Disponibilidade**: o sistema continua funcionando quando é preciso (backup, redundância, proteção contra negação de serviço).

Toda falha de segurança ataca pelo menos um desses três.

## OWASP Top 10 e CWE

- **OWASP Top 10** é a lista de categorias de risco mais comuns em aplicações web, revisada periodicamente (quebrado controle de acesso, falhas criptográficas, injeção, configuração insegura, componentes desatualizados etc.). Serve para priorizar o que estudar e corrigir.
- **CWE** (Common Weakness Enumeration) é o catálogo de fraquezas específicas, cada uma com um ID. É o nível de detalhe: "CWE-89" é SQL injection.
- Regra prática: o OWASP Top 10 diz a **categoria**; o CWE diz a **falha exata**. Ao explicar uma vulnerabilidade, cite o CWE.

## CVSS e severidade qualitativa

- **CVSS** é um número de 0 a 10 que resume a gravidade técnica de uma falha, a partir de vetores (quão fácil é explorar, precisa de autenticação, qual o impacto em confidencialidade/integridade/disponibilidade).
- **Severidade qualitativa** (baixa, média, alta, crítica) é a leitura do CVSS junto com o contexto real: um CVSS 7.5 em um sistema interno de laboratório não é o mesmo risco de um CVSS 7.5 em um sistema exposto com dado de cliente.
- Sempre trate o CVSS como estimativa: ele não sabe do seu contexto, do seu backup, da sua rede.

## MITRE ATT&CK

Catálogo de táticas e técnicas observadas em ataques reais, com IDs no formato `T####`. Útil para ligar uma falha a um comportamento conhecido: **T1190** (explorar aplicação exposta), **T1078** (usar contas válidas), **T1110** (força bruta), **T1552** (credenciais expostas), **T1005** (coletar dado local). Citar o ID dá nome ao que aconteceu e ajuda na detecção.

## Boas práticas

- **Validação de entrada**: nunca confie no que chega do usuário; valide tipo, tamanho e formato na fronteira do sistema.
- **Consulta parametrizada**: monte SQL com parâmetros, nunca concatenando texto. O mesmo vale para comandos de shell e templates.
- **Least privilege**: cada usuário, processo e chave tem só a permissão necessária. Banco de dados não conecta como admin.
- **Patching**: mantenha linguagem, bibliotecas e sistema atualizados; dependência antiga é porta aberta.
- **Backup**: 3 cópias, 2 mídias, 1 fora do local (3-2-1), e teste a restauração de vez em quando.
- **Logs**: registre acesso, erro e mudança de dado; sem log não há detecção nem investigação.
- **Segredo fora do código**: senha e token em variável de ambiente ou cofre, nunca no repositório.
- **Autenticação e autorização separadas**: saber quem é a pessoa não basta, confira se ela pode fazer aquilo.

## Como o agente deve conversar sobre isso

- Perguntar o contexto antes de opinar (lab ou produção, exposto, dado real, autorização).
- Explicar conceito, não entregar ataque: nada de payload pronto, nada de scan.
- Só orientar defesa, correção e detecção, e só para sistema do próprio estudante.
- Usar o formato fixo de impacto/probabilidade/severidade para o estudante comparar casos.
