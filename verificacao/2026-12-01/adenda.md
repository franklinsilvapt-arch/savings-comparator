# Adenda de 1 de dezembro de 2026

Escrita depois do `relatorio.md`, com o que o Franklin decidiu nesse mesmo dia e com a segunda ronda de confirmações.

## Decisões do Franklin

- Trading 212. A promoção acabou. A página trading212.com/pt/interest-on-cash mostrava 2,8% em euros, sobre saldos até 100 000 EUR, juros pagos diariamente. O Franklin leu no ecrã, o domínio recusa leitura automática. A entrada `trading212-eu` passa de 4.2 para 2.8.
- Trading 212 Markets Ltd. Fica nos 2,50%. A página lida é a portuguesa, ou seja a EU GmbH, e a entidade cipriota continua a acompanhar o BCE. A entrada `trading212-cy` não é tocada.
- N26. Muda só o código, de `nunodanm36988c` para `pedrohea74771c`. O texto "Up to €35 welcome bonus" fica como está, por decisão do Franklin, apesar de o artigo dizer que novos clientes não recebem bónus nenhum e que os €35 são o prémio de quem convida. A divergência entre o comparador e o artigo mantém-se por resolver.

## Confirmado na segunda ronda

- Raisin. A página alemã diz "Festgeld-Vergleich 12/2026: Bis zu 4,15 % p. a." e "Zuletzt aktualisiert: Dezember 2026", com 4,15% aos 120 meses. Tínhamos 4,25%. Entra no patch.
- N26. Só o escalão Metal continua publicado, a 1,5% (n26.com/en-eu/savings-account). Standard, Smart e Go não aparecem em lado nenhum. A entrada fica em 1.5 e as outras taxas ficam por confirmar.
- Revolut Polónia. Todas as variantes do URL falharam. Os 2,25% em euros e 3,25% em złoty continuam por confirmar.
- Lightyear. Relido. A página dos Vaults diz 2.54% APY no título, na navegação e no meta, e a de preços diz "Up to 2.51% APY on your Euros". Duas páginas primárias com dois números, e a lista de países continua dentro de um FAQ que não abre. Não entra no patch.
- XTB. A taxa padrão continua sem estar impressa. O PDF dos termos da campanha devolve erro.
- Trade Republic. Todos os URLs tentados falharam. A promoção dos 4% até 1 de março de 2027 continua por confirmar.

## O que o patch faz

`verificacao/2026-12-01/apply.py`, 15 alterações, todas com guarda no valor atual. Testado contra o ficheiro real: todas as guardas passam.

| entrada | campo | de | para |
|---|---|---|---|
| trading212-eu | rate | 4.2 | 2.8 |
| trading212-eu | rate_note e uma nota | promoção | taxa padrão |
| wise-interest | rate | 2.25 | 2.32 |
| ibkr-cash | rate | 1.985 | 2.047 |
| klarna-fixed | terms e rate | 3.24 | 3.70 |
| bigbank-de | terms | 3,00 / 3,15 / 3,50 | 3,10 / 3,25 / 3,55 |
| scalable-fixed | terms | sem 6 meses | 6 meses a 2,75% |
| raisin | rate | 4.25 | 4.15 |
| meta | verified | 2026-11-16 | 2026-12-01 |
| n26-savings | código em OFFER | nunodanm36988c | pedrohea74771c |

## Atenção antes de disparar

O passo de commit do `aplicar-alteracoes.yml` faz `git add data/accounts.json savings-comparator.js`. **Falta lá o `scripts/template.js`**, que é onde vive o código da N26. Sem ele, o `build.py` leva o código novo para o `savings-comparator.js` que fica em produção, o template continua com o código velho, e a próxima build que correr por outro motivo repõe o código antigo sem ninguém dar por isso.

Antes de disparar, acrescenta o caminho a essa linha:

```
git add data/accounts.json scripts/template.js savings-comparator.js
```

Não consegui fazer essa alteração: a app do GitHub que estou a usar não tem permissão para escrever em `.github/workflows/`.

## Resumos estáticos, impacto real

Com a Trading 212 a cair de 4,20% para 2,80%, **o top três muda em 15 dos 30 países**, não só em Portugal como dizia o relatório. Os itens da coleção Savings Countries que precisam de Summary novo:

| país | antes | agora |
|---|---|---|
| AT | Raisin 4.25, Trading 212 4.2, Trade Republic 4 | Raisin 4.15, Trade Republic 4, bunq 3.11 |
| DK | Trading 212 4.2, bunq 3.11, BluOr 2.8 | bunq 3.11, Trading 212 2.8, BluOr 2.8 |
| FI | Raisin 4.25, Trading 212 4.2, Trade Republic 4 | Raisin 4.15, Trade Republic 4, bunq 3.11 |
| FR | Raisin 4.25, Trading 212 4.2, bunq 3.11 | Raisin 4.15, bunq 3.11, Trading 212 2.8 |
| DE | Raisin 4.25, Trading 212 4.2, Bigbank 3.6 | Raisin 4.15, Bigbank 3.6, Scalable 3.25 |
| IS | Trading 212 4.2, bunq 3.11, Revolut 2.75 | bunq 3.11, Trading 212 2.8, Revolut 2.75 |
| IE | Raisin 4.25, Trading 212 4.2, Trade Republic 4 | Raisin 4.15, Trade Republic 4, bunq 3.11 |
| LI | Trading 212 4.2, bunq 3.11, Revolut 2.75 | bunq 3.11, Trading 212 2.8, Revolut 2.75 |
| LU | Trading 212 4.2, Trade Republic 4, bunq 3.11 | Trade Republic 4, bunq 3.11, Trading 212 2.8 |
| NL | Raisin 4.25, Trading 212 4.2, Trade Republic 4 | Raisin 4.15, Trade Republic 4, Revolut 3.5 |
| NO | Trading 212 4.2, bunq 3.11, Revolut 2.75 | bunq 3.11, Trading 212 2.8, Revolut 2.75 |
| PL | Trade Republic 6, Raisin 4.25, bunq 3.11 | Trade Republic 6, Raisin 4.15, bunq 3.11 |
| PT | Trading 212 4.2, Trade Republic 4, Klarna 3.24 | Trade Republic 4, Klarna 3.7, bunq 3.11 |
| ES | Raisin 4.25, Trading 212 4.2, Trade Republic 4 | Raisin 4.15, Trade Republic 4, Openbank 3.25 |
| SE | Trading 212 4.2, bunq 3.11, BluOr 2.8 | bunq 3.11, Trading 212 2.8, BluOr 2.8 |

As contagens por país não mudam, porque nenhuma lista `countries` foi tocada. A data de verificação muda em todos os 30, incluindo o neerlandês do item Netherlands e o polaco do item Poland.

## Traduções

Ficam desatualizadas em `data/i18n.nl.json` e `data/i18n.pl.json`, pelas alterações deste patch: `accounts.trading212-eu.rate_note` e a terceira nota de `accounts.trading212-eu.notes`, `accounts.wise-interest.rate_note`, `accounts.ibkr-cash.rate_note`, `accounts.raisin.rate_note`. As de `klarna-fixed`, `bigbank-de` e `scalable-fixed` não têm taxa no texto traduzido, por isso aguentam.

Continuam por corrigir, de antes desta ronda: `accounts.revolut-savings.by_country.NL.rate_note`, que diz "Tot 2,50%" quando o inglês e a página dizem 2% a 3,50%, e as datas em `accounts.lightyear-vaults.rate_note` e `accounts.ibkr-cash.by_country.PL.rate_note`.

Nada foi traduzido nem escrito no Webflow.
