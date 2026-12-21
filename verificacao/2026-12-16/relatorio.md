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

---

# Segunda passagem, com o Franklin presente (10:00 a 10:25 UTC)

## Aplicado

`apply-auto.py`. [Dry run](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/49772489522) e [aplicação](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/49772558381), ambos com success.

| entry | from | to |
|---|---|---|
| klarna-fixed | 3.70% top, 3.57% at 12 months | 3.24% top, 3.07% at 12 months |
| ibkr-cash | 2.047% | 1.917%, złoty 1.519% |
| bunq-term | 2.11% top | 2.51% top |
| bigbank-de | 3.60% top | 3.70% top |
| bluor-fixed | 2.80% top | 4.25%, 12-month Christmas deposit |
| raisin | 4.15% | 4.05% at 120 months |
| revolut-savings | max €100,000 | max €5,000,000 |
| scalable-instant | 2.60% | 2.60%, note adds 2.85% from 1 January 2027 |

BluOr Bank: a página não diz quando acaba o "Christmas deposit". Com 4.25% passa a primeiro em 21 dos 22 países com página, e segundo na Polónia. Convém vigiar.

Traduções NL e PL atualizadas. Webflow: resumos dos 22 países, mais NL e PL, só no staging. O resumo inglês da Polónia estava atrasado (9 contas) e passou a 10, como nos dados e no texto polaco.

## Por decidir

- `bluor-fixed`, countries. A página aceita agora residentes na UE, no EEE, no Reino Unido e na Suíça. Temos só a UE. Juntaria IS, LI e NO, que não têm página própria.
- Contagens na descrição SEO que não batem certo com os dados: Alemanha diz 16 e são 15, Áustria diz 15 e são 14, Polónia em inglês diz 9 e são 10.
- `trade-republic`, Germany. A página da Alemanha no site, editada a 15/12, fala em 5% até €20,000 até 1 February 2027. Os dados dizem que não há oferta para novos clientes.
- `revolut-savings`, Netherlands. A ficha legal dá 2.50% a 2.75%. A página do produto não diz a taxa por plano. Temos 3.50%.
- `scalable-fixed`. A página fala num prazo de 4 meses, sem taxa.

## Confirmado

bunq Easy Savings, Scalable Festgeld, MeDirect, Openbank ES, Revolut Lituânia e Polónia, países da Trading 212 e da N26.

## Não consegui confirmar, bloqueia a data

Trade Republic, Trading 212 (taxa), N26 (taxas), Wise (cópia de outubro), Lightyear (2.52% e 2.54%), Revolut NL e BUX (taxa do plano Plus).

---

# Terceira passagem, com o que o Franklin enviou e aprovou

`apply-auto-2.py`. [Dry run](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/49776290840) e [aplicação](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/49776359489), ambos com success.

- `trade-republic`, Germany: 5.00% for new clients on up to €20,000 until 1 February 2027 (imagem de traderepublic.com/en-de).
- `trading212-eu` 2.80% e złoty 2.25% reconfirmados (imagem de trading212.com).
- `bluor-fixed`: entram IS, LI e NO. Nota nova com a retenção letã de 25.5% para não residentes (https://bluorbank.lv/storage/dokumenti/visparejie-dokumenti/1-visparejie-dokumenti/en-wht-instrukcija-2025.pdf).
- Traduções NL e PL atualizadas.
- Webflow, só staging: resumo e notas da Alemanha, descrição SEO da Alemanha (15), da Áustria (14) e da Polónia em inglês (10).

---

# 21 December, approved by Franklin

`apply-auto-3.py`:
- Revolut Netherlands: 3.50% to 2.75%. Revolut's pre-contractual sheet in force since 15 October 2026 gives 2.50% to 2.75% by plan. The product page says 2% on the first €2,500 after a 6-month boost for new customers. The note says so. The Netherlands summary does not change, because Revolut is not in its top 3.
- Lightyear Savings Vaults: 2.53% to 2.54% (lightyear.com/en-eu/vaults). The NL and PL notes now say 21 December 2026.
