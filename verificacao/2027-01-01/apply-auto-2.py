#!/usr/bin/env python3
"""Decisions by Franklin on 2027-01-01. Guarded: one mismatch and nothing is
written. meta.verified is not touched.

  scalable-fixed  Adds AT, FR, IT, NL and ES with the 4-month rate of 4.50% for
                  PRIME+ customers, on up to 100,000 EUR. Read on 1 January 2027
                  on at., fr., it., nl. and es.scalable.capital/en/overnight.
                  Germany keeps 2.75%, 3.00% and 3.25%.
  n26-savings     Offer box: new customers get no bonus, only the person who
                  invites does (eupersonalfinance.eu/articles/n26-promo-code).

Use:  python3 verificacao/2027-01-01/apply-auto-2.py [--dry-run]
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA, TPL = ROOT / "data/accounts.json", ROOT / "scripts/template.js"
d = json.loads(DATA.read_text(encoding="utf-8")); tpl = TPL.read_text(encoding="utf-8")
a = {x["id"]: x for x in d["accounts"]}["scalable-fixed"]
done, fails = [], []
def setf(field, old, new):
    if a.get(field) != old: fails.append("scalable-fixed.%s is %r" % (field, a.get(field))); return
    a[field] = new; done.append("scalable-fixed.%s" % field)
setf("countries", ["DE"], ["DE", "AT", "FR", "IT", "NL", "ES"])
setf("countries_source", "official page, Germany only", "official site of each country")
setf("notes", ["Requires an existing Broker or Overnight account. Up to five fixed-term accounts per user.", "Availability outside Germany is not published by Scalable Capital."],
     ["Requires an existing Broker or Overnight account. Up to five fixed-term accounts per user."])
def c(code):
    return {"product": "Fixed-term account, 4 months with PRIME+", "rate": 4.5, "terms": {"4": 4.5},
            "rate_note": "4.50% a year for 4 months, only with the paid PRIME+ plan. Longer terms pay less. Checked on 1 January 2027",
            "max": 100000, "max_note": "Limit for the 4.50% rate",
            "source_url": "https://%s.scalable.capital/en/overnight" % code.lower(),
            "notes": ["The rate is fixed for the 4 months, not for a full year.",
                      "The PRIME+ plan has a monthly fee, which reduces what you earn.",
                      "No early withdrawal, except in exceptional cases.",
                      "The money is placed with one or more banks, each covered up to 100,000€."]}
setf("by_country", None, {k: c(k) for k in ("AT", "FR", "IT", "NL", "ES")})
old, new = '"n26-savings":{t:"Up to €35 welcome bonus",', '"n26-savings":{t:"No bonus for new customers. The person who invites you earns €5 to €35",'
if tpl.count(old) != 1: fails.append("template n26 offer appears %d times" % tpl.count(old))
else: tpl = tpl.replace(old, new); done.append("template.js OFFER n26-savings")
print("\n".join(done)); print(len(done), "changes")
if fails: print("NOTHING WAS WRITTEN", fails); sys.exit(1)
if "--dry-run" in sys.argv: print("--dry-run: nothing written."); sys.exit(0)
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
TPL.write_text(tpl, encoding="utf-8"); print("wrote")
