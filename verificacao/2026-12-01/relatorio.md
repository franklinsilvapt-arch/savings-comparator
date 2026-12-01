# Verificação de 1 de dezembro de 2026: savings comparator

Ficheiro: `data/accounts.json`, 19 entradas, `meta.verified` = 2026-11-16
Em produção em eupersonalfinance.eu/compare-savings-accounts-europe e nas páginas por país
Mapas de afiliado e de oferta: `scripts/template.js`, objetos `AFF` e `OFFER`, lidos no template e não no ficheiro gerado

Taxa de facilidade de depósito do BCE: 2,50%, em vigor desde 16 de setembro de 2026, sem alteração desde a última ronda. Próxima decisão a 17 de dezembro de 2026.

**Nada foi alterado no `data/accounts.json` nem no `scripts/template.js`. Isto é só o relatório.**

## Mudou

- `wise-interest`. From 2.25% to 2.32% on EUR, still net of the 0.26% yearly cost, of which 0.16% to Wise and 0.10% to the fund manager. The page itself says "The rate was last updated 10/11/2026" (wise.com/gb/interest, read 1 December 2026).
- `ibkr-cash`. From 1.985% to 2.047%, still benchmark minus 0.5 percentage points, still nothing on the first €10,000 and still pro-rated below $100,000 of net asset value (interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, 1 December 2026).
- `lightyear-vaults`. Up from 2.48%, but the two Lightyear pages disagree. lightyear.com/en-eu/vaults shows 2.54% APY and lightyear.com/en-eu/pricing shows "Up to 2.51% APY on your Euros" (both read 1 December 2026). See "Não consegui confirmar".
- `klarna-fixed`. The Portuguese table moved in four terms. 3 months from 2.29% to 3.30%, 6 months from 2.42% to 3.40%, 12 months from 2.95% to 3.57% and 18 months from 3.11% to 3.70%. The 9, 24, 36 and 48 month terms are unchanged at 2.54%, 3.15%, 3.19% and 3.24%. The headline rate of the entry would go from 3.24% to 3.70%, at 18 months (klarna.com/pt/conta-poupanca, 1 December 2026). The page contradicts itself, see "Não consegui confirmar".
- `bigbank-de`. The German page now publishes bands rather than single terms, and three of our four figures moved. 3 months from 3.00% to 3.10% (band "3-5 Monate"), 6 months from 3.15% to 3.25% (band "6-8 Monate"), 12 months from 3.50% to 3.55%, 24 months unchanged at 3.60% (band "24-120 Monate"). Minimum €1,000 and maximum €100,000 per contract, unchanged (bigbank.de/festgeld, 1 December 2026).
- `scalable-fixed`. A 6-month term at 2.75% is now published and is not in our `terms` object. The 12 month term is still 3% and the 24 month term still 3.25%, so the entry's headline rate does not change. Minimum from €1, no maximum (de.scalable.capital/festgeld, 1 December 2026).
- `revolut-savings`, Lithuanian page. Our `max` is 100000 with a `max_note` saying "The maximum eligible deposit amount is 100,000€". The LT page now says "The maximum deposit amount is €5,000,000". The NL page still says "The maximum eligible deposit amount is €100,000" (revolut.com/en-LT/instant-access-savings and /en-NL/, 1 December 2026). The two pages use slightly different wording, "maximum deposit" against "maximum eligible deposit", so this may be two different limits rather than a change. Your call.

Effect on the per-country top three: only Portugal changes, and only in the numbers. Klarna stays third and goes from 3.24% to 3.70%. The order is Trading 212 4.20%, Trade Republic 4.00%, Klarna 3.70%. No other country's top three changes order or values, because Wise, IBKR and Lightyear are all well below the top three everywhere they are offered.

## Novo

Nothing to add. One candidate checked and rejected, and one left for you:

- bunq Holiday Savings. A promotional 6-month term deposit at 2.51%, minimum €1,000, maximum €10,000 for the promo rate, Netherlands residents only. **Sign-ups are closed.** The help article says "The sign-up period for our limited-time 2.51% Holiday Savings promotion ended on June 14, 2026", and that it ran from 22 May 2026. Not a candidate (help.bunq.com, 1 December 2026).
- Klarna Conta poupança flex. 2.20% TANB variable, interest accrued daily and paid monthly, no minimum or maximum, withdrawals at any time with no penalty. This is an instant-access EUR product from a bank with a national deposit guarantee, and it is not in the comparator. It is published only on the Portuguese page, in a footnote, so the country list would be PT only on that evidence. Your call whether it goes in (klarna.com/pt/conta-poupanca, footnote 2, 1 December 2026).

## Desapareceu

Nothing. Every entry I could open is still published at its source.

## Afiliados e ofertas

Read from `scripts/template.js`, not from the generated file.

### Links de afiliado, objeto AFF

Only one could be followed end to end:

- `ibkr-cash`, `https://www.interactivebrokers.ie/mkt/?src=iitww1&url=%2Fen%2Fwhyib%2Foverview.php`, HTTP 200, lands on IBKR Ireland's own "Why Trade Globally with IBKR?" page. OK.

Could not be tested. None of these is confirmed broken, they just could not be checked from here:

- `trade-republic`, `https://www.eupersonalfinance.eu/visit/trade-republic`, client error with no status code. Could be a /visit/ redirect that no longer exists. Worth a click.
- `trading212-eu` and `trading212-cy`, both `https://www.eupersonalfinance.eu/visit/trading212`, client error with no status code. Same case.
- `lightyear-vaults` and `wise-interest`, both eupersonalfinance.eu /visit/ links, refused by robots.txt.
- `revolut-savings`, `https://revolut.ngih.net/mOAZg7`, refused by robots.txt.
- `n26-savings`, `https://n26-eu.c2nwa3.net/jRBRGb`, refused by robots.txt.
- `scalable-instant` and `scalable-fixed`, `https://partner.scalable-capital.de/go.cgi?pid=312&...`, refused by robots.txt.

### Ofertas, objeto OFFER

- `trading212-eu` and `trading212-cy`. "Free fractional share worth up to €100", code IITW, article /articles/trading-212-promo-code. The article, dated 30 November 2026, prints the same offer and the same code. Matches.
- `lightyear-vaults`. "Free fractional share worth up to €100", code INVESTINGINTHEWEB, article /articles/lightyear-promo-code. The article, dated 25 November 2026, prints the same. Matches.
- `revolut-savings`. "€10 to €30 in welcome rewards", article /articles/revolut-welcome-promo-bonus. The article confirms "€10-€30 in rewards". Matches. Worth noting that the Spanish and Portuguese offers in the article, both €10, carry an end date of 31/12/2026.
- `n26-savings`. **Does not match.** The comparator says "Up to €35 welcome bonus" with the code `nunodanm36988c`. The article /articles/n26-promo-code, dated 24 November 2026, says the opposite: "In N26's current referral offer (November 2026), new customers don't get a welcome bonus: only the person who invites is rewarded." The €35 is what the referrer earns per friend on the Metal plan, not a welcome bonus for the new customer. The article also prints a different code, `pedrohea74771c`. So both the offer text and the code in `OFFER` are wrong against the article. This is the one to fix first in this file.

No entry was given an affiliate link it did not have, and I have not listed who has none.

## Traduções

The Dutch and Polish translations live in `data/i18n.nl.json` and `data/i18n.pl.json`, both with `translated_from` at 2026-10-21. The Dutch file is already behind the English, before anything in this round:

- `accounts.lightyear-vaults.rate_note`. English says "as of 16 November 2026", Dutch says "stand op 21 oktober 2026".
- `accounts.ibkr-cash.rate_note`. English says "as of 16 November 2026", Dutch says "stand op 20 oktober 2026".
- `accounts.ibkr-cash.by_country.PL.rate_note`. English says "as of 1 November 2026" and 1.904% on złoty, Dutch says "stand op 20 oktober 2026" and 1,795%.
- `accounts.revolut-savings.by_country.NL.rate_note`. English says "2% to 3.50% depending on your plan. Standard pays 2%", Dutch says "Tot 2,50%" with 2% on the first €2,500. The live Dutch page agrees with the English, not with the translation, so this one is simply wrong today.

Lines that go stale if you approve what is under "Mudou", in both `data/i18n.nl.json` and `data/i18n.pl.json`:

- `accounts.wise-interest.rate_note`
- `accounts.ibkr-cash.rate_note`
- `accounts.lightyear-vaults.rate_note`
- `accounts.klarna-fixed.rate_note` and the fourth item of `accounts.klarna-fixed.notes`, which quotes the German table for comparison
- `accounts.bigbank-de.rate_note`
- `accounts.scalable-fixed.rate_note`, if the 6-month term is added
- `accounts.revolut-savings.max_note`, if the Lithuanian limit changes
- `offers.n26-savings.t`, if the N26 offer text is corrected

I did not translate or correct anything.

## Contagens e páginas por país

No `countries` list changes this round:

- `trading212-eu` and `trading212-cy`. Confirmed against the official list by legal entity at helpcentre.trading212.com. EU GmbH covers DE, AT, DK, FI, FR, IS, IE, LI, LU, NL, NO, PT, ES and SE, plus Switzerland which is correctly left out as non-EEA. Markets Ltd covers BG, HR, CZ, EE, GR, HU, IT, LV, LT, MT, PL, CY, RO and SK and SI. Both match the file.
- `n26-savings`. The support page lists Austria, Netherlands, Ireland, Portugal, Slovenia, Greece, Belgium, Finland, Slovakia, Luxembourg, Estonia, Latvia and Lithuania. Thirteen countries, exactly our list.
- `raisin`. The country selector lists Austria, Finland, France, Germany, Ireland, Netherlands, Poland, Spain, the United Kingdom and the United States. Our list is DE, AT, NL, FR, ES, IE, FI and PL, which is the eight EU markets out of that ten. Still right.
- No other entry's availability changed on any page I could read.

So **the account counts in the SEO descriptions of the Savings Countries collection items are all still correct**. Nothing to change there.

## Resumos estáticos por país

Two separate things here.

The content of the Summary rich text changes for **Portugal only**. Its top three rates go from Trading 212 4.20%, Trade Republic 4.00%, Klarna 3.24% to Trading 212 4.20%, Trade Republic 4.00%, Klarna 3.70%. The protection types and the counts in the PT summary do not change.

The date changes for **every country**. If you approve, `meta.verified` goes from 2026-11-16 to the new date, and any summary that prints the verification date goes stale in all 30 Savings Countries items. That includes the Dutch version on the Netherlands item and the Polish version on the Poland item.

One conditional: if the Trading 212 4.20% turns out to have lapsed (see below), the top three changes in every country where Trading 212 appears, which is all 29 of them across the two entries. That would be the bigger regeneration.

Nothing was written to Webflow.

## Não consegui confirmar

- **`trading212-eu`. The most urgent item.** The entry's `rate` is 4.2 and the `rate_note` says "promotional for accounts opened by 30 Nov 2026". The third note spells out the formula, "campaign period until 30 November 2026, ECB deposit facility rate plus 1.70 percentage points, for four months, on a maximum balance of €100,000". **That deadline passed yesterday.** The pages trading212.com/terms/invest and trading212.com/interest-on-cash refuse automated reading, so I could not see whether the campaign ended, was extended or was replaced. The comparator is publishing a rate today whose own stated condition has expired. Needs a click from you, today. If the promotion is gone the entry falls back to the 2.50% standard rate, which would drop Trading 212 out of first place in 14 countries.
- `trade-republic`. The pages traderepublic.com/en-de/interest and the per-country interest pages refuse automated reading. The support page opened but carries no percentages. The 2.50% standard rate is still consistent with an unchanged ECB, but the 4.00% new-client promotion up to €20,000 until 1 March 2027 was not confirmed this round. One thing the support page does say, worth a look: Trade Republic IBAN users in Germany, France and Italy earn interest on unlimited uninvested cash, everyone else up to €50,000. Our `max` of 20000 is about the promo cap, not that one, so the two can coexist, but it is worth checking the entry reads clearly.
- `revolut-savings`, Poland. revolut.com/pl-PL/savings refuses automated reading, so the `by_country.PL` figures of 2.25% on euros and 3.25% on złoty were not confirmed.
- `n26-savings`, the rate. The support page no longer publishes a rate per plan tier. It shows only illustrations and says "These percentages are used for demonstration reasons only and may not be the actual rate", and that rates "may vary depending on the promotional campaign". Our 0.30% / 0.50% / 1.50% tiers cannot be confirmed from that page. The countries are confirmed, the rates are not.
- `lightyear-vaults`, which number. The vaults page says 2.54% APY and the pricing page says "Up to 2.51% APY on your Euros". The pricing page is the one that says plainly "Interest rates shown are what you get after fees", with a fee of 0.15% or less. Neither page carries an update date. The country list is behind a collapsed FAQ that the fetch did not return, so the Belgium exclusion was not reconfirmed either.
- `klarna-fixed`, the page contradicts itself. The table reads 3,30% at 3 months rising to 3,70% at 18 months, and the headline says "Até 3,70%". But footnote 2 on the same page says "taxas TANB garantidas entre 1,84% e 3.24% para prazos de 3 a 48 meses", and the summary box says "3,30% - 3,24% (TANB) entre 3 e 48 meses". Three versions that do not agree. The product table is the most specific of the three, but since this moves Portugal's top three, confirm it by eye before applying. The page also contradicts itself on early withdrawal, the summary box allows it within 14 days of opening and footnote 2 says it is not allowed at all.
- `raisin`, the headline rate. Our entry says 4.25% at 120 months on the German platform. raisin.de/zinsen/festgeld could not be fetched, its robots.txt was unreachable. The country list is confirmed, the rate is not.
- `openbank-es`, a stale condition in the page. The 3.25% TAE and 2.75% TAE figures are confirmed, as is the €900 a month requirement held for four months, and the 0.20% early-cancellation rate. But the page's condition for existing clients still refers to increasing the Openbank balance as at 30 September 2026, a date already past. Either the page is stale or the campaign has rolled over without the text being updated. Worth a look before the next round.
- `medirect-fixed`. Rates confirmed exactly, 3 months 1.00%, 6 months 1.90%, 1 year 2.35%, 2 years 2.40%, minimum 100. But the rate sheet PDF is headed 12 February 2026, which is nine and a half months old. The HTML page shows a modified time of 2026-10-16 and prints no effective date of its own. The figures agree on both, so I take them as current, but the sheet is old.

## Confirmado sem alteração

- `bunq-savings`. Starting 1.61% on the first €10,000, base 1.51% above, bonus 3.11% above your personal threshold, capped at €100,000, raised on 15 October 2026. Exactly as on file.
- `bunq-term`. 3 months 1.76%, 6 months 1.86%, 12 months 2.11%, 24 months 1.91%, from €1,000 up to €100,000, 1% penalty per remaining year. Exactly as on file.
- `revolut-savings`, Lithuania and the Netherlands. LT 1.50% Standard to 2.75% Ultra, with Standard and Plus unlocking 1.50% on the first €5,000. NL 2% to 3.50%, Standard at 2%. Both as on file. Note the LT page contradicts itself in one place, the body says 2.5% to 2.75% and the footnote says 1.5% to 2.75%.
- `scalable-instant`. 2.60% a year on an unlimited balance, no minimum, variable. As on file.
- `bluor-fixed`. 3 months 2.00%, 6 months 2.50%, 12 months 2.70%, 24 months 2.80%, minimum €500. Exactly as on file. The page also publishes 9 months 2.60%, 36 months 2.90% and 60 months 3.00%, which we do not carry.
- `bux-cash`. Prime 2.00% and Plus 1.75% up to €100,000, Basic 0%, and above €100,000 Prime 1.65% and Plus 0%. Exactly as on file. Note the fees page's last-modified date is 2025-12-02, older than the interest page's 2026-06-18.
- `trading212-cy`. 2.50% on euros, tracking the ECB deposit rate, which has not moved. Countries confirmed. The rate itself comes from the ECB being unchanged rather than from the Trading 212 page, which could not be read.

## Próximo passo

Three things want a decision from you, in this order. The Trading 212 promotional rate and its expired deadline. The N26 offer and code in `OFFER`, which contradict the article. The Klarna table, where the page disagrees with itself on the number that moves Portugal's top three.

Nothing in `data/accounts.json`, `scripts/template.js`, the translations or Webflow was touched.
## Acrescento das 17:00 UTC (execução de teste)

Leitura da API das GitHub Actions (GET /repos/franklinsilvapt-arch/REPO/actions/workflows): funcionou nos três repos, sem erro. O `aplicar-alteracoes.yml` aparece e está ativo em depositos-comparator, corretoras-comparator e savings-comparator. Não disparei nenhum workflow.

As rondas foram aplicadas às 16:51 e 16:52 UTC, antes de o `complemento.md` desta pasta ter sido publicado. O resultado da reverificação das entradas que faltavam está nesse ficheiro.
- O mapa AFF do `scripts/template.js` já aponta a Trade Republic para `/visit/traderepublic`, que deu erro de cliente às 16:50 UTC. É o mesmo atalho do broker comparator.

## Correção das 17:30 UTC

- O Franklin confirmou que os links `/visit/` da Trade Republic funcionam. O erro de cliente vinha da ferramenta de leitura e não do link. Retiro o aviso.
- Trade Republic, promoção de 4%. Continua sem fonte primária. Os T&C de promoções (PT, EN, AT e ES, cláusula 2.1.7) só descrevem 4% até 20.000€ durante 2 meses para clientes antigos que convidem alguém, desde 12/11/2026 e sem data de fim. A taxa padrão também não está impressa em documento nenhum. A oferta de 4% para novos clientes até 01/03/2027 só aparece em fontes secundárias (Rankia, DutchReview). Precisa de um clique teu na app ou no browser.
