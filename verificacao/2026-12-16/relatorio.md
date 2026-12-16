# Verificação automática de 16 de dezembro de 2026: savings comparator

Nada foi aplicado em `data/accounts.json`. `meta.verified` fica em 2026-12-01. Não houve dispatch, nem mudanças nas traduções ou no Webflow.

## Porque é que esta ronda ficou curta

- 79 páginas oficiais (todas as fontes guardadas nos dados) foram bloqueadas antes de o pedido chegar aos sites. O erro foi `PROVENANCE_REQUIRED`: "The user did not answer an earlier permission request in time". A ferramenta de leitura pediu uma autorização e não havia ninguém para a dar. Não foi falha dos sites.
- Só abriram páginas devolvidas pela pesquisa. Com isso esgotou-se o limite de 100 chamadas à web por execução: 91 leituras pedidas (79 bloqueadas) e 9 pesquisas.
- BCE: facilidade de depósito a 2,50% desde 16/09/2026 (https://www.ecb.europa.eu/mopo/implement/sf/html/index.en.html, cópia de 3/11/2026). Próxima decisão a 17/12/2026, amanhã. Se mexer, as taxas variáveis mudam antes da ronda de 1 de janeiro.

## Lido, mas não aplicado

- `raisin`. We publish 4.15% at 120 months. https://www.raisin.com/de-de/geldanlage/zinsradar/ says "bis zu 4,05 % p. a." and was updated on 1 December 2026, without naming the term. The indexed title of raisin.com/de-de/festgeld also says 4,05%. O valor provável é 4.05%, mas falta ver o prazo na página. Se mudar, o resumo muda nos 8 países da Raisin (DE, AT, NL, FR, ES, IE, FI, PL), sem alterar a ordem do top 3.
- `revolut-savings`, Netherlands. We publish 2% to 3.50%. The information sheet in force since 15 October 2026 shows 2.50% on Standard and Plus up to €2,500 (1.25% above), 2.50% on Premium up to €5,000 (1.50% above), 2.50% on Metal and 2.75% on Ultra up to €100,000 (2.50% above): https://www.revolut.com/en-NL/legal/pre-contractual-information-instant-access-savings-account/. A 1/12 a página do produto confirmava os nossos números. Duas fontes da Revolut em conflito. Pesa no resumo dos Países Baixos, onde a Revolut é terceira com 3.5%.
- `revolut-savings`, maximum. The same sheet caps deposits at €5,000,000. We publish €100,000.
- `lightyear-vaults`. We publish 2.53%. https://lightyear.com/en-pt/vaults shows 2.54% APY and the indexed en-eu title says 2.49%.

## Afiliados e ofertas (scripts/template.js contra os artigos no CMS)

- `n26-savings`. O código bate certo. O texto "Up to €35 welcome bonus" continua a contradizer o artigo, que diz que novos clientes não recebem bónus. Os €35 são de quem convida no plano Metal. Decisão tua de 1/12, sem mudança.
- `n26-savings`, link. O template usa `n26-eu.c2nwa3.net/jRBRGb` e o artigo usa `n26-eu.c2nwa3.net/4aVjo0`.
- Trading 212, Lightyear e Revolut batem certo. As ofertas da Revolut em Espanha e Portugal acabam a 31/12/2026.
- Os links de afiliado não foram testados nesta execução.

## Não consegui confirmar

Nenhuma das 19 contas ficou confirmada, por isso todas bloqueiam a data.
