#!/usr/bin/env python3
"""Interest column fix, approved by Franklin on 2027-01-01. Guarded: one
mismatch and nothing is written. Rates and meta.verified do not change.

The column applied the headline rate to a full year even when it only lasts a
few months. Now:
  - a fixed term under 12 months counts its own months only;
  - a promotional rate counts until promo.until and then promo.then, the
    standard rate, for the rest of the 12 months. With promo.then null (Trade
    Republic in Poland, standard zloty rate not published in our data) only the
    promotional period counts;
  - when less than a year is counted, the card says how many months.
New field in accounts.json: promo {until, then}, for Trade Republic (every
country except France) and Scalable Capital in Germany.

Use:  python3 verificacao/2027-01-01/apply-auto-3.py [--dry-run]
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA, TPL = ROOT / "data/accounts.json", ROOT / "scripts/template.js"
d = json.loads(DATA.read_text(encoding="utf-8")); tpl = TPL.read_text(encoding="utf-8")
A = {x["id"]: x for x in d["accounts"]}; done, fails = [], []
def promo(name, o, rate, until, then):
    if o.get("rate") != rate or "promo" in o: fails.append("%s: rate %r, promo %r" % (name, o.get("rate"), o.get("promo"))); return
    o["promo"] = {"until": until, "then": then}; done.append("%s promo until %s, then %s" % (name, until, then))
tr = A["trade-republic"]["by_country"]
for c, o in tr.items():
    if c == "FR": continue
    if c == "DE": promo("TR DE", o, 5.0, "2027-02-01", 2.75)
    elif c == "PL": promo("TR PL", o, 6.0, "2027-04-01", None)
    else: promo("TR " + c, o, 4.0, "2027-03-01", 2.75)
missing = [c for c in A["trade-republic"]["countries"] if c not in tr]
if missing: fails.append("TR countries with no by_country: %s" % missing)
promo("Scalable DE", A["scalable-instant"]["by_country"]["DE"], 6.0, "2027-03-01", 2.85)

OLD = '''function interest(a){
  const cap = a.max == null ? state.amount : Math.min(state.amount, a.max);
  return cap * a.rate / 100;
}'''
NEW = '''/* Juros dos próximos 12 meses. Um prazo fixo mais curto conta só os seus meses. Uma taxa
   promocional (promo.until, promo.then) conta até à data de fim e depois a taxa normal. */
function period(a){
  if (a.type === "fixed" && a.terms){
    const k = Object.keys(a.terms).map(Number).sort((p,q)=>p-q), r = k.filter(m => a.terms[m] === a.rate);
    return { first: Math.min(1, (r.length ? r : k).slice(-1)[0] / 12), then: null };
  }
  if (a.promo){
    const days = (new Date(a.promo.until + "T00:00:00") - new Date()) / 864e5;
    return { first: Math.max(0, Math.min(1, Math.ceil(days) / 365)), then: a.promo.then };
  }
  return { first: 1, then: null };
}
function interest(a){
  const cap = a.max == null ? state.amount : Math.min(state.amount, a.max), p = period(a);
  return cap / 100 * (a.rate * p.first + (p.then || 0) * (1 - p.first));
}
function interestNote(a){
  const p = period(a);
  return T.gross + (p.first < 1 && p.then == null ? ", " + months(Math.max(1, Math.round(p.first * 12))) : "");
}'''
SUBS = [(OLD, NEW),
 ('''+ '<div class="sc-s">' + T.gross + '</div></div>\'''', '''+ '<div class="sc-s">' + interestNote(a) + '</div></div>\''''),
 ('''for the first year on the amount you entered, capped at each provider's limit. "''', '''for the first year on the amount you entered, capped at each provider's limit. Terms under a year count only their own months, and promotional rates count until they end, then the standard rate. "'''),
 ('''tot de limiet van elke aanbieder. "''', '''tot de limiet van elke aanbieder. Bij looptijden korter dan een jaar tellen alleen die maanden mee. Actietarieven tellen tot de einddatum, daarna geldt de standaardrente. "'''),
 ('''do limitu każdego dostawcy. "''', '''do limitu każdego dostawcy. Przy okresach krótszych niż rok liczymy tylko te miesiące. Stawki promocyjne liczymy do dnia ich zakończenia, a potem stawkę standardową. "''')]
for o, n in SUBS:
    if tpl.count(o) != 1: fails.append("template: %r appears %d times" % (o[:60], tpl.count(o)))
    else: tpl = tpl.replace(o, n); done.append("template: " + n[:50].replace("\n", " "))
print("\n".join(done)); print(len(done), "changes")
if fails: print("NOTHING WAS WRITTEN", fails); sys.exit(1)
if "--dry-run" in sys.argv: print("--dry-run: nothing written."); sys.exit(0)
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
TPL.write_text(tpl, encoding="utf-8"); print("wrote")
