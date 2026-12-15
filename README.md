# Spreadsheet Customer Totals

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ekonevin370/spreadsheet-customer-totals/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ekonevin370/spreadsheet-customer-totals/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty **One Spreadsheet Formula That Saves an Hour**:
https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684

One Google Sheets `QUERY` formula that turns a raw orders list
(Customer | Date | Amount) into per-customer totals with each customer's
last order date, sorted biggest spender first — no pivot table to rebuild.
The entry text includes a tiny worked example, a when-to-use line, and an
error checklist (spill blocking, text-as-numbers, stray spaces, wrong
column order, date formatting).

## Run

```bash
python3 main.py
```

Writes the entry (UTF-8, 1–1000 chars) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) and verifies it by reading it back.

## License

MIT — see [LICENSE](LICENSE).
