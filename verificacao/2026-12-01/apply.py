#!/usr/bin/env python3
"""Applies the approved 2026-12-01 verification changes to data/accounts.json.

Approved by Franklin on 2026-12-01. Every change carries a guard on the current
value. If any field is not what the patch expects, nothing is written and the
script exits 1.

Sources and reasoning in verificacao/2026-12-01/relatorio.md and adenda.md.

  trading212-eu  4.20% -> 2.80%   The promotional rate ran until 30 Nov 2026 and
                                  is over. trading212.com/pt/interest-on-cash
                                  showed 2,8% on EUR on 1 Dec 2026, on balances
                                  up to 100 000 EUR. Read on screen by Franklin,
                                  the page refuses automated fetching.
  wise-interest  2.25% -> 2.32%   wise.com/gb/interest, "2.32% on EUR" after the
                                  0.26% annual fee, "last updated 10/11/2026"
  ibkr-cash      1.985% -> 2.047% interactivebrokers.ie pricing table, EUR tier
                                  above 10,000, "2.047% (BM - 0.5%)", IBKR Pro
  klarna-fixed   grid + 3.24 ->   klarna.com/pt/conta-poupanca product table
                 3.70             (3,30 / 3,40 / 2,54 / 3,57 / 3,70 / 3,15 /
                                  3,19 / 3,24). The page contradicts itself in a
                                  footnote and a summary box: the product table
                                  is the source used.
  bigbank-de     grid             bigbank.de/festgeld bands, paid at maturity:
                                  3-5 Monate 3,10, 6-8 Monate 3,25, 12 Monate
                                  3,55, 24-120 Monate 3,60. Best rate stays 3.6.
  scalable-fixed grid             de.scalable.capital/festgeld now publishes a
                                  6-month term at 2,75%. 12 and 24 unchanged, so
                                  the headline rate stays 3.25.
  raisin         4.25% -> 4.15%   raisin.com/de-de/festgeld, "Festgeld-Vergleich
                                  12/2026: Bis zu 4,15 % p. a.", 120 months,
                                  "Zuletzt aktualisiert: Dezember 2026"

Left alone on purpose:
  trading212-cy  stays at 2.50%. Franklin's decision on 2026-12-01: the 2,8% is
                 the EU GmbH page and the Cypriot entity keeps the ECB rate.
  lightyear-vaults  stays at 2.48%. The vaults page says 2.54% APY and the
                 pricing page says "Up to 2.51%". Two primary pages, two
                 numbers, so nothing moves until one of them is settled.
  n26-savings    stays at 1.5. Only the Metal tier is still published.
  revolut-savings  the Lithuanian page now says "The maximum deposit amount is
                 EUR 5,000,000" while the Dutch page keeps "maximum eligible
                 deposit amount is EUR 100,000". Different wording, possibly a
                 different limit, so max is left at 100000.

It also changes two strings in scripts/template.js:
  - the N26 referral code in the OFFER map, from nunodanm36988c to
    pedrohea74771c, which is the code the article /articles/n26-promo-code
    prints. Franklin's decision on 2026-12-01 was to change the code only and
    leave the offer text as it is, even though the article says new customers
    get no welcome bonus. That mismatch stays recorded in the report.
  - the Trade Republic affiliate slug in the AFF map, from
    /visit/trade-republic to /visit/traderepublic. Franklin's decision on
    2026-12-01 was to standardise on the unhyphenated slug. WARNING: this only
    works once /visit/traderepublic exists on eupersonalfinance.eu. Until then
    the Trade Republic clicks go nowhere.

IMPORTANT about scripts/template.js: the workflow's commit step must include it.
Without it the built savings-comparator.js would carry the new values while the
template still held the old ones, and the next unrelated build would silently
put the old ones back.

Usage:  python3 verificacao/2026-12-01/apply.py
        python3 verificacao/2026-12-01/apply.py --dry-run
"""
import collections, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/accounts.json"
TEMPLATE = ROOT / "scripts/template.js"
DRY = "--dry-run" in sys.argv

d = json.loads(DATA.read_text(encoding="utf-8"), object_pairs_hook=collections.OrderedDict)
A = {a["id"]: a for a in d["accounts"]}
fails, done = [], []

def guard(cond, msg):
    if not cond:
        fails.append(msg)
    return cond

def setf(aid, field, old, new, where=None):
    t = A.get(aid) if where is None else where
    if not guard(t is not None, "%s: unknown id" % aid):
        return
    cur = t.get(field)
    if not guard(cur == old, "%s.%s is %r, patch expected %r" % (aid, field, cur, old)):
        return
    t[field] = new
    done.append("%-18s %-14s %r -> %r" % (aid, field, old, new))

def setnote(aid, old, new):
    t = A.get(aid)
    if not guard(t is not None, "%s: unknown id" % aid):
        return
    hits = [i for i, x in enumerate(t.get("notes", [])) if x == old]
    if not guard(len(hits) == 1, "%s: found %d notes equal to the expected one, wanted 1" % (aid, len(hits))):
        return
    t["notes"][hits[0]] = new
    done.append("%-18s %-14s note replaced" % (aid, "notes"))

# 1. Trading 212 EU GmbH: the promotion ended on 30 November 2026.
setf("trading212-eu", "rate", 4.2, 2.8)
setf("trading212-eu", "rate_note",
     "4.20% promotional for accounts opened by 30 Nov 2026, for 4 months, on balances up to €100,000. Standard rate 2.50%",
     "2.80% on euros, on balances up to €100,000. Paid daily, no minimum. Variable")
setnote("trading212-eu",
        "Promotional terms confirmed on 2026-11-03 in Trading 212's own Invest Promo Rate Terms: campaign period until 30 November 2026, ECB deposit facility rate plus 1.70 percentage points, for four months, on a maximum balance of €100,000. With the ECB at 2.50% that is 4.20%. The standard EUR rate is 2.50%.",
        "The 4.20% promotional rate ran until 30 November 2026 and has ended. On 1 December 2026 Trading 212's own interest page showed 2.80% on euros, on balances up to €100,000, with no promotional rate advertised. The page refuses automated reading, so the figure was read on screen.")

# 2. Wise
setf("wise-interest", "rate", 2.25, 2.32)
setf("wise-interest", "rate_note",
     "Net of the 0.26% yearly cost. Variable",
     "Net of the 0.26% yearly cost, as of 10 November 2026. Variable")

# 3. IBKR
setf("ibkr-cash", "rate", 1.985, 2.047)
setf("ibkr-cash", "rate_note",
     "Benchmark minus 0.5%, as of 16 November 2026. Variable",
     "Benchmark minus 0.5%, as of 1 December 2026. Variable")

# 4. Klarna, Portuguese table
setf("klarna-fixed", "terms",
     {"3": 2.29, "6": 2.42, "9": 2.54, "12": 2.95, "18": 3.11, "24": 3.15, "36": 3.19, "48": 3.24},
     {"3": 3.3, "6": 3.4, "9": 2.54, "12": 3.57, "18": 3.7, "24": 3.15, "36": 3.19, "48": 3.24})
setf("klarna-fixed", "rate", 3.24, 3.7)

# 5. Bigbank DE
setf("bigbank-de", "terms", {"3": 3.0, "6": 3.15, "12": 3.5, "24": 3.6},
     {"3": 3.1, "6": 3.25, "12": 3.55, "24": 3.6})

# 6. Scalable Capital Festgeld, new 6-month term
setf("scalable-fixed", "terms", {"12": 3.0, "24": 3.25},
     {"6": 2.75, "12": 3.0, "24": 3.25})

# 7. Raisin
setf("raisin", "rate", 4.25, 4.15)
setf("raisin", "rate_note",
     "Top rate on the German platform, at 120 months. Varies by market and partner bank",
     "Top rate on the German platform, at 120 months, as of December 2026. Varies by market and partner bank")

setf("meta", "verified", "2026-11-16", "2026-12-01", where=d["meta"])

# 8 and 9. Two one-line changes in scripts/template.js.
#    8. The N26 referral code in the OFFER map.
#    9. The Trade Republic affiliate slug in the AFF map, from /visit/trade-republic
#       to /visit/traderepublic. Franklin's decision on 2026-12-01: the site is
#       standardising on the unhyphenated slug. This only works once
#       /visit/traderepublic exists on eupersonalfinance.eu.
TPL_TROCAS = [
    ('"n26-savings":{t:"Up to €35 welcome bonus",c:"nunodanm36988c",a:"/articles/n26-promo-code"}',
     '"n26-savings":{t:"Up to €35 welcome bonus",c:"pedrohea74771c",a:"/articles/n26-promo-code"}',
     "n26-savings", "OFFER code", "nunodanm36988c -> pedrohea74771c"),
    ('"trade-republic":"https://www.eupersonalfinance.eu/visit/trade-republic"',
     '"trade-republic":"https://www.eupersonalfinance.eu/visit/traderepublic"',
     "trade-republic", "AFF link", "/visit/trade-republic -> /visit/traderepublic"),
]
tpl = TEMPLATE.read_text(encoding="utf-8")
for old, new, aid, what, label in TPL_TROCAS:
    hits = tpl.count(old)
    if guard(hits == 1, "scripts/template.js: found %d occurrences of the %s line, wanted 1" % (hits, aid)):
        tpl = tpl.replace(old, new)
        done.append("%-18s %-14s %s" % (aid, what, label))

for x in done:
    print("  ", x)
print("\n%d changes." % len(done))

if fails:
    print("\nNOTHING WAS WRITTEN. %d problems:" % len(fails))
    for f in fails:
        print("  ", f)
    sys.exit(1)

if DRY:
    print("\n--dry-run: nothing written.")
    sys.exit(0)

DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", DATA.relative_to(ROOT))
TEMPLATE.write_text(tpl, encoding="utf-8")
print("wrote", TEMPLATE.relative_to(ROOT))
print("\nNow run scripts/build.py, and commit scripts/template.js along with"
      " data/accounts.json and savings-comparator.js.")
