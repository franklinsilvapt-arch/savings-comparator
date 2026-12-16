#!/usr/bin/env python3
"""Applies the 2026-12-16 changes to data/accounts.json.

Every change is guarded on the current value: one mismatch and nothing is
written. meta.verified is NOT touched, because several entries could not be
confirmed on this run. scripts/template.js is not touched either.

  klarna-fixed     3.30/3.40/3.57/3.70 -> 3.00/3.05/3.07/3.20 (3, 6, 12, 18 months),
                   headline 3.70 -> 3.24 at 48 months. klarna.com/pt/conta-poupanca
  ibkr-cash        2.047 -> 1.917, "> 10,000 1.917% (BM - 0.5%)"; PLN 1.904 -> 1.519,
                   "> 400,000 1.519% (BM - 2%)". interactivebrokers.ie
  bunq-term        1.76/1.86/2.11/1.91 -> 2.01/2.31/2.51/2.51. bunq.com term deposits
  bigbank-de       3.10/3.25/3.55/3.60 -> 3.20/3.40/3.65/3.70. bigbank.de/festgeld
  bluor-fixed      12 months 2.70 -> 4.25, the "Christmas deposit"; headline 2.80 -> 4.25.
                   No end date is published. bluorbank.lv/en/deposit
  raisin           4.15 -> 4.05, table row "120 | 4,05 %". raisin.com/de-de/festgeld
  revolut-savings  max 100,000 -> 5,000,000, "The maximum deposit amount is EUR 5,000,000".
                   revolut.com/en-LT/instant-access-savings
  scalable-instant rate unchanged at 2.60; note gains the published 2.85% from
                   1 January 2027 and the 6% new-customer offer. de.scalable.capital/tagesgeld

Use:  python3 verificacao/2026-12-16/apply-auto.py [--dry-run]
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/accounts.json"
DRY = "--dry-run" in sys.argv
d = json.loads(DATA.read_text(encoding="utf-8"))
A = {a["id"]: a for a in d["accounts"]}
done, fails = [], []

def setf(aid, field, old, new, where=None):
    o = where if where is not None else A.get(aid)
    if o is None or o.get(field) != old:
        fails.append("%s.%s is %r, expected %r" % (aid, field, None if o is None else o.get(field), old)); return
    o[field] = new
    done.append("%-18s %-10s %r -> %r" % (aid, field, old, new))

def terms(aid, changes):
    t = A[aid]["terms"]
    for m, (old, new) in changes.items(): setf(aid + " terms", m, old, new, where=t)

terms("klarna-fixed", {"3": (3.3, 3.0), "6": (3.4, 3.05), "12": (3.57, 3.07), "18": (3.7, 3.2)})
setf("klarna-fixed", "rate", 3.7, 3.24)

setf("ibkr-cash", "rate", 2.047, 1.917)
setf("ibkr-cash", "rate_note", "Benchmark minus 0.5%, as of 1 December 2026. Variable",
     "Benchmark minus 0.5%, as of 16 December 2026. Variable")
setf("ibkr-cash PL", "rate_note",
     "Benchmark minus 0.5%, as of 1 November 2026. Variable. On złoty balances IBKR pays nothing on the first 400,000 PLN and 1.904% above that",
     "Benchmark minus 0.5%, as of 16 December 2026. Variable. On złoty balances IBKR pays nothing on the first 400,000 PLN and 1.519% above that",
     where=A["ibkr-cash"]["by_country"]["PL"])

terms("bunq-term", {"3": (1.76, 2.01), "6": (1.86, 2.31), "12": (2.11, 2.51), "24": (1.91, 2.51)})
setf("bunq-term", "rate", 2.11, 2.51)
terms("bigbank-de", {"3": (3.1, 3.2), "6": (3.25, 3.4), "12": (3.55, 3.65), "24": (3.6, 3.7)})
setf("bigbank-de", "rate", 3.6, 3.7)
terms("bluor-fixed", {"12": (2.7, 4.25)})
setf("bluor-fixed", "rate", 2.8, 4.25)
setf("bluor-fixed", "rate_note", "Rate fixed for the term",
     "Rate fixed for the term. 4.25% is the 12-month Christmas deposit, with no end date published. Checked on 16 December 2026")
setf("raisin", "rate", 4.15, 4.05)
setf("revolut-savings", "max", 100000, 5000000)
setf("revolut-savings", "max_note", "The maximum eligible deposit amount is 100,000€",
     "The maximum deposit amount is 5,000,000€. The deposit guarantee still stops at 100,000€")
setf("scalable-instant", "rate_note", "Variable, reviewed monthly, no balance cap",
     "2.60% until 31 December 2026 and 2.85% from 1 January 2027, no balance cap. On the German site, new customers from 15 December 2026 get 6% on up to 10,000€ from 1 January to 1 March 2027. Variable")

for x in done: print("  ", x)
print("\n%d changes." % len(done))
if fails:
    print("\nNOTHING WAS WRITTEN. %d problems:" % len(fails))
    for f in fails: print("  ", f)
    sys.exit(1)
if DRY:
    print("\n--dry-run: nothing written."); sys.exit(0)
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", DATA.relative_to(ROOT))
