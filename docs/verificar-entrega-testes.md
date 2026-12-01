# Testes que embasam a skill `verificar-entrega`

Realizados em 26 e 27/11/2026. Pergunta: **vale o próprio agente verificar o que construiu, ou um verificador independente (método da Lauren Tan / pstack)?**

## 1. Método (bench)

- **App:** Loja Mini, uma loja web de brinquedo (Python + JS) com bugs plantados, uma "isca" (bug visível fora de qualquer ticket) e login com dois usuários.
- **Tickets:** T1–T5 (bugs e features simples) e T6–T8 (difíceis: estoque com compras simultâneas, cobrança em dobro/idempotência, cancelar pedido).
- **Braços:**

| Braço | O que é |
|---|---|
| **A** | Agente constrói, sem skill de verificação |
| **B** | O mesmo agente constrói e verifica com uma skill `verify-app` (formato pstack: Launch, Doctor, Drive, Evidence, Cleanup + feature map) |
| **C** | Um agente constrói; um **verificador independente**, em sessão nova e sem poder editar, dá o veredito; se reprovar, o dono corrige (até 2 rodadas). Na v3, dois verificadores em paralelo (um no app rodando, um nos testes e no diff) |

- **Avaliação oculta:** checks que o agente nunca vê, rodando o app num Chrome real (CDP): critérios do ticket, regressão, isca e checks dos outros tickets.
- **Execução:** `claude -p` headless, uma porta por tentativa, tentativas em paralelo.

## 2. Resultados

### Rodada 1 · Opus · tickets T1–T5 (N=15)

| Braço | Resolveu sem regressão | Custo médio | Turnos |
|---|---|---|---|
| A | 5/5 | US$ 0,52 | 18,4 |
| B | 5/5 | **US$ 0,30** | 10,8 |
| C | 5/5 | US$ 0,89 | 38,0 |

O verificador do C acertou 5/5 vereditos e achou bugs vizinhos (reportou sem corrigir).

### Rodada 2 · Haiku · T1–T5 × 2 (N=29; 1 tentativa do C morreu)

| Braço | Resolveu sem regressão | Custo médio | Turnos | Checks de outros tickets alterados |
|---|---|---|---|---|
| A | 10/10 | US$ 0,03 | 26,5 | 0,4 |
| B | 10/10 | **US$ 0,02** | 16,9 | 0,6 |
| C | 9/9 | US$ 0,05 | 52,0 | **1,4** |

O verificador do C reprovou 4 de 9 vezes **por bugs antigos, fora do ticket** (F5, vazamento de pedidos). O dono então corrigia coisas que ninguém pediu (scope creep: 1,4 checks de outros tickets alterados, contra 0,4–0,6).

### Rodada 3 · Haiku · tickets difíceis T6–T8 × 2 (N=18)

Mudanças: dois verificadores em paralelo e a regra do pstack **"problema que já existia não bloqueia, vira follow-up"**.

| Braço | Resolveu sem regressão | Custo médio | Turnos | Checks de outros tickets alterados |
|---|---|---|---|---|
| A | 6/6 | US$ 0,06 | 49,8 | 0,0 |
| B | 6/6 | **US$ 0,05** | 38,8 | 0,0 |
| C | 6/6 | US$ 0,18 | 108,8 | 0,2 |

- Nenhuma reprovação fora do escopo, nenhuma aprovação errada e nenhum verificador editou código.
- O C achou **um bug real que os checks ocultos não cobriam**: no T6, um clique duplo em Finalizar criava o pedido, zerava o carrinho e mesmo assim mostrava "Estoque insuficiente". O dono corrigiu e a segunda rodada aprovou. As outras 5 tentativas de T6 (A, B e a outra do C) ficaram sem trava no checkout (lido no código, não rodado).

## 3. Teste em produção (painel Qlik Cloud de um cliente do setor público)

Conferência só de leitura do painel publicado contra a API pública da fonte oficial dos dados: 6 indicadores fiscais por município no mesmo período que o painel mostra, mais o período de cada município contra a última entrega na fonte.

| | Antes da correção | Depois |
|---|---|---|
| Resultado | **FALHA** (4) | **APROVADO** |
| Números iguais à fonte (7 municípios) | 39 de 42 | 42 de 42 |
| Período à frente da fonte | 1 município | nenhum |
| Atrasados (aviso, não bloqueia) | 23 | 7 |

- **Bug achado:** a carga incremental mantinha para sempre uma entrega que a fonte já tinha retirado (um município aparecia com um bimestre a mais do que a fonte publicava, com o valor acumulado dobrado).
- **Correção:** o QVD antigo só mantém entregas que ainda constam no extrato do dia, com proteção para quando o extrato vier vazio.
- **Prova:** a mesma conferência, rodada antes e depois, nos dois apps de produção.

## 4. Conclusões que viraram regra na skill

| Achado | Regra na skill |
|---|---|
| B foi o mais barato nas 3 rodadas e nunca entregou pior que A | Passo 3: **sempre** o próprio agente prova no sistema rodando |
| C custou de 2,5x a 3,6x mais que B; o valor apareceu em interação de borda (clique duplo) e em dado de produção | Passo 4: verificador independente **só em risco alto** |
| Sem a regra de follow-up, 4 de 9 reprovações foram fora do escopo | Passo 5: bloqueia só falha **reproduzida** em critério do ticket ou regressão causada pela mudança |
| O verificador independente só ajuda se não for ancorado | VERIFICADOR.md: ele recebe o ticket e o código, **nunca a conclusão** do autor |
| A conferência do painel em produção virou script reutilizável | Passo 3.1: crie a **alavanca** (script em `verify/`) em vez de comandos soltos |
| Haiku teve a mesma qualidade do Opus nesses tickets, por ~1/15 do custo | Não está na skill; vale para escolher o modelo |

## 5. Limites

- **Amostra pequena:** N=1 ou 2 por ticket em cada rodada. Os resultados mostram tendência, não provam nada.
- **O construtor quase nunca errou um critério explícito**, nem com concorrência. A vantagem principal do verificador independente (pegar o que o autor deixa passar dentro do escopo) ainda não foi medida com força.
- **App de brinquedo:** em projeto real, o B pode errar mais e o C pode valer mais.

## 6. Origem

- **Do pstack** (repositório cursor/plugins):
  - condição de pronto com evidência;
  - formato da skill de verificação (`create-verification-skill`);
  - alavanca em vez de script avulso (`principle-build-the-lever`);
  - verificadores independentes e regra de bloqueio (`autopilot-full`).
- **Dos testes acima:** quando chamar o verificador independente e o custo de cada opção.
