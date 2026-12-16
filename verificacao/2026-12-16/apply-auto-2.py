#!/usr/bin/env python3
"""Second set of 2026-12-16 changes to data/accounts.json, from what Franklin
sent and approved that day. Guarded: one mismatch and nothing is written.
meta.verified is not touched.

  trade-republic DE  2.50 -> 5.00 for new customers on up to 20,000 EUR until
                     1 February 2027. Screenshot of traderepublic.com/en-de:
                     "Activate 5 % interest for new customers on cash up to
                     20,000 EUR ... Until 01.02.2027."
  trading212-eu      2.80% reconfirmed, trading212.com/pt/interest-on-cash
  trading212-cy PL   2.25% on zloty reconfirmed on the same page
  bluor-fixed        countries gains IS, LI and NO. The bank's page accepts
                     residents of the EU, the EEA, the UK and Switzerland.
                     Approved by Franklin. A note adds the 25.5% Latvian
                     withholding, from the bank's own instructions for
                     non-residents (en-wht-instrukcija-2025.pdf)

Use:  python3 verificacao/2026-12-16/apply-auto-2.py [--dry-run]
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
def sub(name, o, field, old, new):
    v = o[field]
    if v.count(old) != 1: fails.append("%s.%s: text not found once" % (name, field)); return
    o[field] = v.replace(old, new); done.append("%s.%s" % (name, field))

tr = A["trade-republic"]; de = tr["by_country"]["DE"]
setf("TR DE", de, "rate", 2.5, 5.0)
setf("TR DE", de, "rate_note", "2.50% (ECB deposit rate) on all cash, no cap and no new-client promotion. Checked on 12 November 2026. Variable",
     "5.00% for new clients until 1 February 2027, on up to 20,000€, once you activate interest in the app. Existing clients and balances above the cap earn 2.50% (ECB deposit rate). Checked on 16 December 2026. Variable")
setf("TR DE", de, "max", None, 20000)
de["max_note"] = "5.00% applies up to 20,000€. Cash above that earns 2.50%"
setf("TR DE", de, "source_url", "https://traderepublic.com/en-de/interest", "https://traderepublic.com/en-de")
sub("TR", tr, "rate_note", "No new-client offer in Germany or France. Checked on 13 November 2026.",
    "In Germany, 5.00% for new clients until 1 February 2027. No new-client offer in France. Checked on 13 November 2026, Germany on 16 December 2026.")
eu = A["trading212-eu"]
i = [k for k, n in enumerate(eu["notes"]) if "On 1 December 2026 Trading 212's own interest page" in n]
if len(i) != 1: fails.append("trading212-eu note")
else:
    eu["notes"][i[0]] = eu["notes"][i[0]].replace("On 1 December 2026 Trading", "On 16 December 2026 Trading"); done.append("trading212-eu.notes")
sub("trading212-cy PL", A["trading212-cy"]["by_country"]["PL"], "rate_note", "21 October 2026", "16 December 2026")
b = A["bluor-fixed"]
if any(c in b["countries"] for c in ("IS", "LI", "NO")): fails.append("bluor countries")
b["countries"] = [c for c in d["meta"]["eea"] if c in b["countries"] or c in ("IS", "LI", "NO")]; done.append("bluor-fixed.countries")
N = "Latvia withholds 25.5% on interest paid to non-residents. A tax residence certificate, sent to the bank at least two months before the interest is paid, can lower that to the rate in your country's tax treaty."
if N in b["notes"]: fails.append("bluor note")
b["notes"].append(N); done.append("bluor-fixed.notes")
setf("bluor-fixed", b, "countries_source", 'rule: "service available to EU residents"', "rule: the bank accepts residents of the EU, the EEA, the UK and Switzerland")
print("\n".join(done)); print(len(done), "changes")
if fails: print("NOTHING WAS WRITTEN", fails); sys.exit(1)
if "--dry-run" in sys.argv: print("--dry-run: nothing written."); sys.exit(0)
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print("wrote")
