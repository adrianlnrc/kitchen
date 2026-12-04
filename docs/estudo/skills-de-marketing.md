# Skills de marketing da cozinha

O que cada skill do domínio `marketing` faz, quando usar e quem do time de startup usa. Os arquivos
ficam em `dominios/marketing/<skill>/SKILL.md`. A primeira nasceu da aula de funil de vendas
([estudo](funil-de-vendas.md)); as outras são adaptações em português de
[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT).

## Visão geral

| Skill | Responde | Quem usa |
|---|---|---|
| `contexto-de-produto` | O que todo mundo precisa saber da empresa antes de opinar? | Todos leem; Marketing cuida da voz e do posicionamento; Chefe e Growth propõem aprendizados |
| `funil-de-marketing` | Como a pessoa vai de "nunca ouvi falar" a "quero testar"? | Growth, Chefe |
| `pesquisa-de-cliente` | O que o cliente realmente quer, e quem são as personas? | Produto, Atendimento, Growth, Marketing |
| `benchmark-de-concorrentes` | O que o mercado faz, cobra e promete? | Growth, Marketing, Produto, Financeiro |
| `testes-ab` | Esse resultado é real? Dá para trocar? | Growth, Chefe |
| `criativos-de-anuncio` | Qual anúncio manter, matar ou testar a seguir? | Growth lê o resultado; Marketing escreve as variantes |
| `conversao-de-pagina` | Por que a landing page não converte? | Growth, Marketing |

Ordem natural: contexto de produto → mercado e cliente (benchmark, pesquisa) → funil → campanhas e
página → testes → o aprendizado volta para o contexto de produto.

---

## 1. `contexto-de-produto`

**O que é:** um documento por empresa com tudo que uma análise de marketing ou vendas precisa:
produto, ICP, personas, dores, concorrentes, diferencial, objeções, a linguagem do cliente, provas,
metas e aprendizados. É o ponto de partida de todas as outras skills, para ninguém perguntar de novo.

**Quando usar:** ao começar a trabalhar numa empresa, quando o público ou o posicionamento mudar, e
para registrar o que um teste provou.

**Destaques:**
- As "4 forças" da troca de solução: o que empurra o cliente para fora da solução atual, o que atrai
  para a sua, o hábito que prende e o medo de trocar.
- A linguagem do cliente vai com as palavras dele, literais.
- **Aprendizados:** cada linha diz o que foi provado, com a evidência (teste, número, volume) e a
  situação (`ativo`, `observar`, `aposentado`). Só entra com a aprovação do dono, e nada se apaga:
  o aposentado fica com o motivo, para ninguém testar de novo.

**No time:** `times/startup/empresa/contexto-de-produto.md` (Comandinha, fictício). Os aprendizados
aprovados vão para `/data/OpenBot/Shared/startup/aprendizados.md`.

## 2. `funil-de-marketing`

**O que é:** o funil de marketing de ponta a ponta, a partir das suas anotações: mercado, ICP e
personas, canais inbound e outbound, topo, meio e fundo de funil com a métrica que decide cada
etapa, roteiro de experimento, rastreamento e atribuição.

**Quando usar:** ao ler os números do funil, escolher um canal, propor um experimento de aquisição ou
escrever a pauta de um conteúdo.

**Destaques:**
- O que separa inbound de outbound é **quem dá o primeiro passo**, não se é pago.
- Compare canais por CAC e conversão até pagante, nunca por alcance ou clique.
- Cada peça de conteúdo tem uma etapa e um objetivo.
- **Atribuição:** uma fonte de verdade para a contagem (onde o dinheiro entra); nunca somar o que
  Google, Meta e GA dizem; perguntar "como você conheceu a gente?" no cadastro.

## 3. `pesquisa-de-cliente`

**O que é:** como tirar sinal de tickets, entrevistas, pesquisas, cancelamentos e avaliações, e como
montar personas dentro do ICP a partir de dados.

**Quando usar:** ao montar ou revisar personas, ao ler feedback ou motivos de cancelamento, ou quando
alguém perguntar o que os clientes realmente querem.

**Destaques:**
- Três modos: analisar o que já existe, garimpar o que é público (avaliações de concorrentes, grupos
  do nicho) e perguntar (entrevistas e pesquisas).
- De cada fonte saem: o trabalho que o cliente quer fazer (funcional, emocional, social), as dores, o
  gatilho, o resultado desejado, a linguagem e as alternativas.
- Toda conclusão leva um **nível de confiança** (alta com 3+ fontes, média com 2, baixa com 1).
- Persona só com **5 ou mais dados** do mesmo segmento; sem dados, ela é provisória e diz de onde
  veio. A persona que representa todo mundo não representa ninguém.

## 4. `benchmark-de-concorrentes`

**O que é:** benchmark de mercado com perfis datados de cada concorrente: promessa, preço,
funcionalidades, avaliações e para onde o produto deles vai.

**Quando usar:** ao estudar o mercado, comparar preço ou promessa, ou antes de afirmar que um
concorrente "não tem" algo.

**Destaques:**
- Três camadas sempre separadas: **observado** (com fonte e data), **inferido** (marcado como tal) e
  **implicação** (como pergunta).
- "Não observado" não é "não tem"; nunca afirmar o motivo de um concorrente.
- As avaliações de 3 e 4 estrelas dos concorrentes mostram o que o cliente quer e ninguém entrega.
- No fim, um resumo lado a lado: onde o mercado é igual (a promessa que não diferencia mais) e onde
  há lacuna confirmada.

## 5. `testes-ab`

**O que é:** como planejar, acompanhar e ler testes A/B e como manter uma fila de experimentos.

**Quando usar:** ao propor um teste, decidir se um resultado é real, ou comparar uma página, criativo
ou fluxo novo com o atual. É a skill do "tudo baseado em dados".

**Destaques:**
- Hipótese escrita: "porque <dado>, acreditamos que <mudança> vai causar <resultado> para <público>;
  saberemos quando <métrica> chegar a <valor>".
- Uma variável por teste; uma métrica principal; métricas de proteção que não podem piorar.
- Tabela de tamanho de amostra: com conversão de 3%, detectar +20% pede ~14 mil visitas por
  variante. Sem volume, o resultado é sorte.
- **Não espiar e parar cedo.** Sem diferença significativa não quer dizer "igual".
- Fila priorizada por ICE (impacto, confiança, facilidade) e um registro de cada teste, cujo padrão
  reutilizável vira aprendizado no contexto de produto.

## 6. `criativos-de-anuncio`

**O que é:** como ler o desempenho dos anúncios e decidir o próximo criativo com base em dados e na
linguagem do cliente.

**Quando usar:** ao analisar campanhas, comparar criativos ou escrever o briefing de um anúncio.

**Destaques:**
- Ordenar por **pagante**, não por clique: CTR alto com pouca ativação é promessa ou público errado.
- Para cada criativo: a promessa, o ângulo, a etapa do funil e o nível de consciência do público.
- **Cruzar com o produto:** se o anúncio promete algo que o onboarding esconde ou que só existe num
  plano mais caro, a ativação cai. Isso vira pedido de produto no canal Melhorias.
- Toda ideia nova cita de onde veio (anúncio vencedor, avaliação, comentário); nada de número ou
  depoimento inventado.
- Limites de texto do Google (título de 30, descrição de 90 caracteres) e da Meta (125 visíveis).

## 7. `conversao-de-pagina`

**O que é:** diagnóstico de landing page, página de preços ou formulário que não converte.

**Quando usar:** ao revisar uma página de captação ou de preço, ou antes de propor trocar uma landing
page.

**Destaques:**
- Primeiro: quanto a página converte hoje, de onde vem o tráfego e qual promessa trouxe a pessoa.
- Ordem de impacto: promessa clara em 5 segundos, título que bate com o anúncio, uma chamada para
  ação principal, hierarquia visual, prova, objeções respondidas e atrito.
- A recomendação vem dividida em ganhos rápidos, mudanças de alto impacto, ideias de teste e
  alternativas de texto, cada uma com a evidência.

---

## E as de vendas?

O domínio `vendas` completa o caminho depois do cadastro: `funil-de-vendas` (PLG × SLG, bow-tie,
métricas e "Do funil para o produto"), `onboarding-e-ativacao`, `prevencao-de-churn` e
`precificacao`. Lista em [`dominios/README.md`](../../dominios/README.md).

## O que ficou de fora do repositório original

As skills de execução de canal: SEO técnico e programático, presença em respostas de IA, loja de
apps, pop-ups, e-mail frio, imprensa, eventos, influenciadores, comunidade, SMS, diretórios. Entram
quando houver um uso real.
