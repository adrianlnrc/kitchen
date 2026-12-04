# kitchen

A minha **cozinha**: o fluxo de desenvolvimento com agentes que eu uso em todos os projetos.
Inspirado na "cozinha Michelin" da Lauren Tan (poteto): em vez de escrever o código, eu invisto no
ambiente (ferramentas, skills e verificação) até a brigada de agentes entregar com qualidade sem eu
estar lá; eu testo o que chega na `dev` e aprovo a ida para produção. O meu nome continua em cada entrega.

> **Verification + Environment = Confidence**

**Comece por [docs/comece-aqui.md](docs/comece-aqui.md)** (o que configurar, canais, bots) e veja
[como cada ideia da Lauren Tan está aqui](docs/estudo/agent-workflow.md).

[![Estrutura da cozinha](docs/cozinha-estrutura.png)](docs/cozinha-estrutura.excalidraw)

*Clique na imagem para abrir o `.excalidraw`; a fonte do desenho é
[`docs/cozinha-estrutura.desenho.json`](docs/cozinha-estrutura.desenho.json), gerada com a skill
[`desenho`](skills/desenho/SKILL.md).*

## Como funciona

1. **Outer loop:** o Agente de contexto lê os canais (GitHub Issues e Discord hoje, chat do OpenBot),
   reúne contexto, reproduz o problema, junta pedidos parecidos e, em feature nova ou projeto novo, faz o
   **grilling** comigo até a intenção e a condição de pronto ficarem claras. Bug vai direto da
   reprodução para o brief.
2. **Inner loop:** o Chef planeja; o Dev implementa com as skills de domínio do projeto; a política
   de risco decide quem prova: o próprio Dev (risco normal) ou um Verificador independente (risco
   alto). O Dev dá o merge na `dev`; o Chef me manda a prévia, com prints e roteiro, para eu testar
   no Mac ou no iPhone; com a minha review, o Chef promove a `dev` para a `main`
   ([git flow](docs/git-flow.png)).
3. **O ambiente melhora sozinho:** toda falha repetida vira arquitetura, tipo, lint, teste ou skill,
   para o próximo agente não conseguir repetir o erro.

## Estrutura

| Pasta | O que tem |
|---|---|
| [`agentes/`](agentes/README.md) | A brigada: Agente de contexto, Chef, Dev e Verificador |
| [`skills/`](skills/) | Skills da cozinha, globais: [`verificar-entrega`](skills/verificar-entrega/SKILL.md) e [`desenho`](skills/desenho/SKILL.md) |
| [`dominios/`](dominios/README.md) | Biblioteca de skills de domínio, instaladas por projeto |
| [`modelos/`](modelos/cozinha.yaml) | `cozinha.yaml` e o workflow do check `cozinha / checar` para um projeto novo |
| [`cli/`](cli/) | Scripts da cozinha: `conferir-ambiente`, `classificar-risco`, `checar-pr`, `registrar-pr`, `livro-de-erros`, `sincronizar-dominios`, `iniciar-projeto`, `gerar-importacao`, `testar` e outros |
| [`metricas/`](metricas/README.md) | As métricas da escada de confiança (o registro por PR fica no servidor) |
| [`docs/`](docs/) | Desenho, [decisões](docs/decisoes.md), [perguntas e respostas](docs/estudo/perguntas-e-respostas.md), estudo do pstack, bench da verificação e prompts |

## Começar numa máquina nova

```bash
cli/instalar-cozinha          # liga as skills da cozinha em ~/.claude/skills e lista os plugins
```

## Ligar um projeto à cozinha

```bash
cp modelos/cozinha.yaml <projeto>/      # e ajuste domínios, verificação e risco
cli/sincronizar-dominios <projeto>      # instala as skills de domínio declaradas
```

As CLIs têm `--verificar`, que só mostra o que fariam. `cli/testar` roda os testes delas numa pasta
temporária.

## Base

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) (Lauren Tan): `poteto-mode`, verificação, `correct`, `reflect`.
- [skills do Matt Pocock](https://github.com/mattpocock/skills): só o `grilling`, e só no Agente de contexto e no Chefe do time de startup.
- [OpenBot](https://github.com/nightly-labs/openbot): agentes persistentes, filas e navegador (runtime).
