#!/usr/bin/env python3
"""Write the spreadsheet-formula entry to entry.txt."""
import os

ENTRY = """Customer totals, no pivot table (Google Sheets)
Orders in A:C, headers row 1: Customer | Date | Amount. Paste in E2:
=QUERY(A2:C,"select A,sum(C),max(B) where A<>'' group by A order by sum(C) desc label A 'Customer',sum(C) 'Total',max(B) 'Last order'",0)

Example input (A2:C4):
Ana | 2026-01-03 | 60
Ben | 2026-01-08 | 40
Ana | 2026-01-10 | 40
Exact result spilled from E2:
Customer | Total | Last order
Ana | 100 | 2026-01-10
Ben | 40 | 2026-01-08

When to use: monthly customer reports where you'd rebuild a pivot/SUMIF list as orders land - this self-refreshes, biggest spender first.

Error checklist:
- Spill blocked/#REF!: clear cells right of/below E2.
- Totals too low: Amount/Date as text; reformat number/date - QUERY skips text amounts.
- Customer twice: stray spaces ('Ana ' != 'Ana'); trim names. Empty rows drop via where A<>''.
- Wrong columns: keep Customer,Date,Amount order, or edit A/B/C in range and query alike.
- Last order as number: format that column as Date.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back mismatch"
    print(f"wrote {len(written)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
