#!/usr/bin/env python3
"""Franklin, 2027-01-01: remove the N26 offer box. New customers get no bonus,
so there is no sign-up offer to show. The affiliate link on the button stays.

Use:  python3 verificacao/2027-01-01/apply-auto-4.py [--dry-run]
"""
import sys
from pathlib import Path
TPL = Path(__file__).resolve().parents[2] / "scripts/template.js"
OLD = '"n26-savings":{t:"No bonus for new customers. The person who invites you earns €5 to €35",c:"pedrohea74771c",a:"/articles/n26-promo-code"},\n'
s = TPL.read_text(encoding="utf-8")
if s.count(OLD) != 1: print("NOTHING WAS WRITTEN: appears %d times" % s.count(OLD)); sys.exit(1)
print("ok  OFFER n26-savings removed")
if "--dry-run" in sys.argv: print("--dry-run: nothing written."); sys.exit(0)
TPL.write_text(s.replace(OLD, ""), encoding="utf-8"); print("wrote")
