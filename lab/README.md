# Lab: SQL injection de propósito

> **CÓDIGO VULNERÁVEL DE PROPÓSITO.** Só para estudo, na sua máquina, com dado fictício.

Dois arquivos, mesma aplicação, uma diferença:

| Arquivo | Consulta | Porta |
|---------|----------|-------|
| `app.py` | montada por concatenação de texto (vulnerável, CWE-89) | 8000 |
| `app_fixed.py` | parametrizada com `?` (corrigida) | 8001 |

Usa só a biblioteca padrão do Python (`sqlite3` + `http.server`), então roda no Termux sem instalar nada. O banco é local: `lab/lab.db`, com um usuário fictício `admin` / `senha123`.

## Roteiro de teste

1. Rode a versão vulnerável:
   ```bash
   cd lab
   python app.py
   ```
2. Abra `http://127.0.0.1:8000` no navegador do celular/PC.
3. Login normal: `admin` / `senha123` → "logado como admin".
4. Login com senha errada: `admin` / `errada` → "usuário ou senha inválidos".
5. Agora observe o **terminal** onde o app roda: cada tentativa imprime o SQL executado. É ali que se vê a entrada do usuário virando parte do comando.
6. O que testar como entrada (sem precisar de payload pronto): coloque uma aspa simples `'` no campo usuário e veja o erro de SQL aparecer na tela. Repare em duas falhas de uma vez: a injeção (CWE-89) e o vazamento de detalhe interno (CWE-209).
7. Pare com `Ctrl+C` e rode a versão corrigida:
   ```bash
   python app_fixed.py
   ```
8. Repita os passos 3, 4 e 6 em `http://127.0.0.1:8001`. O login normal continua funcionando; a aspa simples agora é tratada como texto e o erro interno não aparece.

## O que observar

- **Mesma entrada, resultados diferentes.** A diferença não está no formulário, está em como a consulta é construída.
- **Log do terminal.** Ver o SQL impresso é o jeito mais direto de entender a falha.
- **Mensagem de erro.** Vazar erro de banco na tela entrega pistas para quem está atacando.

## Limpeza

O banco `lab/lab.db` é gerado na primeira execução. Para recomeçar do zero, apague **só esse arquivo** e rode de novo.

## Depois de testar

Leia `skills/vulnerability-analysis/SKILL.md` para ver o formato de análise (CWE, MITRE, impacto/probabilidade/severidade) e o `agent/knowledge/security-basics.md` para o pano de fundo. Se quiser uma análise do seu próprio código, peça ao agente com o contexto: lab ou produção, exposto ou não, dado real ou fictício, autorização.
