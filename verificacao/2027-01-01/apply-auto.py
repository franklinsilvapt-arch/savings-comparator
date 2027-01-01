#!/usr/bin/env python3
"""Changes from the 2027-01-01 round. Requested by Franklin on the same day.
Guarded: one mismatch and nothing is written. meta.verified is not touched.

  scalable-instant  2.60 -> 2.85 from 1 January 2027, read on Scalable's AT, FR,
                    IT, NL and ES sites and de.scalable.capital/zinsanpassung.
                    Germany: 6% for new customers on up to 10,000 EUR from
                    1 January to 1 March 2027 (German site only).
  lightyear-vaults  2.54 -> 2.75 (lightyear.com/en-eu/vaults). Portugal 2.72,
                    a different fund (lightyear.com/en-pt/vaults).
  ibkr-cash         2.19 -> 2.564, PLN 1.853 -> 1.724
                    (interactivebrokers.ie pricing-interest-rates.php)
  raisin            4.05 -> 4.00, now at 60 and 120 months
                    (raisin.com/de-de/festgeld/, copy of 31 December 2026)
  bigbank-de        3.70 -> 3.80 and every term (bigbank.de/festgeld/, copy of
                    31 December 2026)
  bluor-fixed       same rates, Christmas deposit still on the page

Use:  python3 verificacao/2027-01-01/apply-auto.py [--dry-run]
"""
import json, sys
from pathlib import Path
DATA = Path(__file__).resolve().parents[2] / "data/accounts.json"
d = json.loads(DATA.read_text(encoding="utf-8"))
A = {a["id"]: a for a in d["accounts"]}
done, fails = [], []
def setf(name, o, field, old, new):
    if o.get(field) != old: fails.append("%s.%s is %r" % (name, field, o.get(field))); return
    o[field] = new; done.append("%s.%s: %r -> %r" % (name, field, old, new))

a = A["scalable-instant"]
setf("scalable", a, "rate", 2.6, 2.85)
setf("scalable", a, "rate_note", "2.60% until 31 December 2026 and 2.85% from 1 January 2027, no balance cap. On the German site, new customers from 15 December 2026 get 6% on up to 10,000€ from 1 January to 1 March 2027. Variable",
     "2.85% since 1 January 2027, no balance cap. Checked on 1 January 2027. Variable")
setf("scalable", a, "by_country", None, {"DE": {
    "rate": 6.0,
    "rate_note": "6.00% for new customers since 15 December 2026, on up to 10,000€, from 1 January to 1 March 2027. Existing customers, balances above the cap and everyone after that date earn 2.85%. Checked on 1 January 2027. Variable",
    "max": 10000,
    "max_note": "6.00% applies up to 10,000€. Cash above that earns 2.85%, with no cap",
    "source_url": "https://de.scalable.capital/zinsanpassung"}})
a = A["lightyear-vaults"]
setf("lightyear", a, "rate", 2.54, 2.75)
setf("lightyear", a, "rate_note", "APY, tracks the ECB overnight rate, as of 21 December 2026. Variable", "APY, tracks the ECB overnight rate, as of 1 January 2027. Variable")
setf("lightyear", a, "by_country", None, {"PT": {
    "rate": 2.72, "rate_note": "APY, tracks the ECB overnight rate, as of 1 January 2027. Variable",
    "notes": ["This is a J.P. Morgan money market fund, not a deposit. Capital is at risk and there is no deposit guarantee."],
    "source_url": "https://lightyear.com/en-pt/vaults"}})
a = A["ibkr-cash"]
setf("ibkr", a, "rate", 2.19, 2.564)
setf("ibkr", a, "rate_note", "Benchmark minus 0.5%, as of 21 December 2026. Variable", "Benchmark minus 0.5%, as of 1 January 2027. Variable")
setf("ibkr PL", a["by_country"]["PL"], "rate_note", "Benchmark minus 0.5%, as of 21 December 2026. Variable. On złoty balances IBKR pays nothing on the first 400,000 PLN and 1.853% above that",
     "Benchmark minus 0.5%, as of 1 January 2027. Variable. On złoty balances IBKR pays nothing on the first 400,000 PLN and 1.724% above that")
a = A["raisin"]
setf("raisin", a, "rate", 4.05, 4.0)
setf("raisin", a, "rate_note", "Top rate on the German platform, at 120 months, as of December 2026. Varies by market and partner bank", "Top rate on the German platform, at 60 and 120 months, as of December 2026. Varies by market and partner bank")
a = A["bigbank-de"]
setf("bigbank", a, "rate", 3.7, 3.8)
setf("bigbank", a, "terms", {"3": 3.2, "6": 3.4, "12": 3.65, "24": 3.7}, {"3": 3.3, "6": 3.5, "12": 3.8, "24": 3.8})
a = A["bluor-fixed"]
setf("bluor", a, "rate_note", "Rate fixed for the term. 4.25% is the 12-month Christmas deposit, with no end date published. Checked on 16 December 2026", "Rate fixed for the term. 4.25% is the 12-month Christmas deposit, with no end date published. Checked on 1 January 2027")
print("\n".join(done)); print(len(done), "changes")
if fails: print("NOTHING WAS WRITTEN", fails); sys.exit(1)
if "--dry-run" in sys.argv: print("--dry-run: nothing written."); sys.exit(0)
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print("wrote")
