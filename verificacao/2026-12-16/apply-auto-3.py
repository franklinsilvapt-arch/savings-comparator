#!/usr/bin/env python3
"""Third set of changes from the 2026-12-16 round, approved by Franklin on
2026-12-21. Guarded: one mismatch and nothing is written. meta.verified is not
touched.

  revolut-savings NL  3.50 -> 2.75. Revolut's pre-contractual sheet for the
                      Netherlands, in force since 15 October 2026: 2.50% on
                      Standard and Plus up to 2,500 EUR (1.25% above), Premium
                      2.50% up to 5,000 EUR (1.50% above), Metal 2.50%, Ultra
                      2.75% up to 100,000 EUR (2.50% above). The product page
                      says 2% on the first 2,500 EUR for Standard, Plus and
                      Premium after a 6-month boosted rate for new customers.
                      Franklin approved going with the legal sheet.
  lightyear-vaults    2.53 -> 2.54, lightyear.com/en-eu/vaults ("2.54% APY")

Use:  python3 verificacao/2026-12-16/apply-auto-3.py [--dry-run]
"""
import json, sys
from pathlib import Path
DATA = Path(__file__).resolve().parents[2] / "data/accounts.json"
d = json.loads(DATA.read_text(encoding="utf-8"))
A = {a["id"]: a for a in d["accounts"]}
done, fails = [], []
def setf(name, o, field, old, new):
    if o.get(field) != old: fails.append("%s.%s is %r" % (name, field, o.get(field))); return
    o[field] = new; done.append("%s.%s" % (name, field))

nl = A["revolut-savings"]["by_country"]["NL"]
setf("revolut NL", nl, "rate", 3.5, 2.75)
setf("revolut NL", nl, "rate_note", "2% to 3.50% depending on your plan. Standard pays 2%. Variable",
     "2.50% to 2.75% depending on your plan: 2.50% on Standard and Plus up to €2,500 (1.25% above), on Premium up to €5,000 (1.50% above) and on Metal, 2.75% on Ultra up to €100,000. New customers get a boosted rate on up to €25,000 for 6 months. Revolut's product page says 2% on the first €2,500 after the boost, its pre-contractual sheet says 2.50%. Checked on 21 December 2026. Variable")
setf("revolut NL", nl, "source_url", "https://www.revolut.com/en-NL/instant-access-savings/",
     "https://www.revolut.com/en-NL/legal/pre-contractual-information-instant-access-savings-account/")
ly = A["lightyear-vaults"]
setf("lightyear", ly, "rate", 2.53, 2.54)
setf("lightyear", ly, "rate_note", "APY, tracks the ECB overnight rate, as of 1 December 2026. Variable",
     "APY, tracks the ECB overnight rate, as of 21 December 2026. Variable")
print("\n".join(done)); print(len(done), "changes")
if fails: print("NOTHING WAS WRITTEN", fails); sys.exit(1)
if "--dry-run" in sys.argv: print("--dry-run: nothing written."); sys.exit(0)
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print("wrote")
