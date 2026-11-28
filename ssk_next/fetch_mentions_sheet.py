"""Ekspor tab `mentions_daily` (Google Sheets dashboard harian) ke CSV lokal — HANYA BACA.

Pakai (kredensial disuntik dari service Railway, tidak dicetak):
  railway run -s jkt48-daily -- uv run --python 3.12 --with gspread==6.1.2 --with google-auth==2.35.0 \
      python ssk_next/fetch_mentions_sheet.py
Keluaran: ssk_next/data/mentions_daily_kini.csv  (date, handle, nama, mentions, unique_authors, mention_views)
Isi tab = agregat per member per hari (query `(@member) -from:member -filter:replies -filter:nativeretweets`,
jendela 1 hari WIB, tanpa handle fans). Tidak ada penulisan ke Sheets.
"""
import csv
import json
import os
import sys
from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials

OUT = Path(__file__).resolve().parent / "data" / "mentions_daily_kini.csv"


def main():
    raw = os.environ.get("GOOGLE_SA_JSON", "").strip()
    sid = os.environ.get("SHEET_ID", "").strip()
    if not raw or not sid:
        sys.exit("GOOGLE_SA_JSON / SHEET_ID tidak ada (jalankan lewat `railway run`)")
    info = json.loads(raw) if raw.startswith("{") else json.loads(Path(raw).read_text())
    creds = Credentials.from_service_account_info(info, scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"])
    ws = gspread.authorize(creds).open_by_key(sid).worksheet("mentions_daily")  # tidak membuat tab baru
    rows = ws.get_all_values()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(rows)
    dates = sorted({r[0] for r in rows[1:] if r and r[0]})
    print(f"{len(rows) - 1} baris, {len({r[1] for r in rows[1:]})} handle, tanggal {dates[0]} .. {dates[-1]}, header {rows[0]}")


if __name__ == "__main__":
    main()
