# 🤖 DIO Agent — versão do blaset

Fiz um fork do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) para estudar segurança de aplicações de um jeito prático. O agente base é um mentor de estudos da DIO; nesta cópia eu quis que ele também soubesse olhar para uma falha de segurança no código da própria pessoa e ajudar a entender, medir e corrigir.

A ideia não é transformar o mentor em pentester. É o oposto: quero que ele pergunte o contexto antes de abrir a boca, explique a falha sem entregar ataque pronto e só ajude a defender o que é meu.

## O que eu especializei e por quê

O repositório base ensina, monta plano de estudos e revisa portfólio, mas não tinha nada sobre vulnerabilidade. Como o meu foco de estudo é segurança (AppSec), criei uma skill `vulnerability-analysis` que segue um processo fixo: pergunta o contexto (lab ou produção, exposto na internet, dado real, autorização), identifica a falha com a classe CWE, explica a exploração só em nível conceitual, cita a técnica MITRE ATT&CK com ID, avalia impacto e probabilidade, separa a severidade técnica (base) do risco no contexto atual, propõe a correção com código e fecha pedindo revalidação depois do fix.

Também deixei um lab `lab/` com um login SQLite de propósito vulnerável (SQL montado por concatenação, CWE-89) e a versão corrigida com consulta parametrizada, para o ciclo inteiro acontecer na prática.

## O que criei ou alterei

Criei:
- `skills/vulnerability-analysis/SKILL.md` e `README.md` — a skill nova.
- `agent/knowledge/security-basics.md` — vulnerabilidade/ameaça/risco, tríade CIA, OWASP Top 10 e CWE, CVSS vs severidade qualitativa, MITRE ATT&CK e boas práticas.
- `lab/app.py`, `lab/app_fixed.py`, `lab/README.md` — o lab de SQL injection.

Alterei (só acrescentando):
- `agent/persona.md` — ganhou a seção "Modo AppSec".
- `AGENTS.md` — linha nova na tabela de skills e `security-basics.md` na base de conhecimento.
- `README.md` — linha da skill na tabela e este topo.

## Como rodar no OpenCode

```
cd dio-agent-security
opencode
```

O OpenCode lê o `AGENTS.md` da pasta e já carrega a persona, as skills e o knowledge. Depois é só pedir em português, por exemplo: "meu login em SQLite tem SQL injection? é um projeto de estudo, roda só na minha máquina, sem dado real. me explica e mostra como corrigir". Ele deve perguntar o contexto antes de sugerir qualquer coisa — se não perguntar, me avisa que é bug na skill.

Para ver o lab: `python lab/app.py` (porta 8000, versão vulnerável) e `python lab/app_fixed.py` (porta 8001, corrigida). Só usa biblioteca padrão do Python, roda no Termux.

## A melhoria que escolhi

A resposta de análise de vulnerabilidade sai **sempre no mesmo formato**, que separa a gravidade da falha do risco no ambiente declarado:

```
Impacto: <baixo|médio|alto|crítico> — <o que acontece se for explorado>
Probabilidade: <baixa|média|alta> — <o que facilita ou dificulta>
Severidade técnica (base): <baixa|média|alta|crítica> (CVSS estimado: <0.0–10.0>, quando der) — <gravidade da falha em si>
Risco no contexto atual: <baixo|médio|alto|crítico> — <frase justificando pelo ambiente declarado>
```

O motivo é simples: sem formato fixo cada resposta inventa uma escala e não dá para comparar dois casos. Com ele, consigo colocar lado a lado a severidade técnica de uma falha e o risco dela no meu contexto. Os dois números podem divergir — por exemplo, severidade técnica alta (CVSS 9.8) e risco baixo num lab local — e isso é esperado. O CVSS entra como estimativa, não como número oficial.

## Iteração da skill

A v1 juntava severidade e contexto na mesma leitura e gerou saída ambígua (uma "Severidade: baixa" ao lado de um CVSS 9.8). A v2 separou as duas em linhas obrigatórias: "Severidade técnica (base)" (a falha em si, com CVSS estimado) e "Risco no contexto atual" (ajustado pelo ambiente declarado). Os dois valores podem divergir, e isso é esperado.

## Evidências

![Análise do lab/app.py](images/01-analise-lab.jpg)
Análise do `lab/app.py`: CWE-89 e CWE-209, técnica T1190 do MITRE ATT&CK, impacto/probabilidade/severidade técnica e risco no contexto, e a correção parametrizada.

![Revalidação do lab/app_fixed.py](images/02-revalidacao.jpg)
Nova análise do `lab/app_fixed.py` confirmando que o SQL Injection foi mitigado, com severidade técnica separada do risco no contexto.

![Pergunta de contexto sobre Ubuntu exposto](images/03-pergunta-contexto.jpg)
Cenário do Ubuntu exposto: o agente orienta a reduzir a exposição mas não sugere nenhum comando antes de confirmar se há dado real no servidor.

## Limitações desta versão

- Análise é qualitativa e feita por LLM: a classe CWE e o CVSS podem vir errados, precisa de validação humana.
- A skill só cobre falhas no **próprio** código/servidor do usuário; não é scanner nem faz varredura.
- O lab tem só SQL injection e uma única tabela com senha em texto puro; outros tópicos do OWASP ficam na teoria do knowledge.
- Aprovação/merge no repo base não existe aqui: é fork de estudo, sem PR aberto.
- Não há testes automatizados dos scripts do lab; a validação foi manual (login normal, login errado, aspa simples e comparação das duas versões).

Créditos e agradecimento ao [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e à [DIO](https://dio.me) pelo agente base e pela estrutura de skills.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | Analisa uma falha de segurança no seu próprio código: CWE, MITRE, impacto e correção | "Meu login em SQLite tem SQL injection? Como corrijo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
