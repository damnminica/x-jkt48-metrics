"""Riwayat hasil Senbatsu Sousenkyo JKT48 (2014–2019, 2024) dari Wikipedia → data/ssk_history.csv.

Pakai: uv run --python 3.12 --with pandas==2.2.3 --with lxml==5.3.0 --with requests==2.32.3 python ssk_next/fetch_history.py
Sumber: https://en.wikipedia.org/wiki/JKT48_single%27s_members_election (tabel "Election results" tiap edisi).
Kolom: tahun, peringkat (angka; 'nr' = tidak berperingkat tapi dicatat di tabel), nama, suara (final),
       untuk 2024 juga peringkat/suara hasil sementara 1 & 2.
"""
import io
import re
import sys
from pathlib import Path

import pandas as pd
import requests

URL = "https://en.wikipedia.org/w/index.php?title=JKT48_single%27s_members_election&action=render"
OUT = Path(__file__).resolve().parent / "data" / "ssk_history.csv"


def num(v):
    if isinstance(v, (int, float)) and not pd.isna(v):  # read_html sudah mengubah "219,616" jadi 219616.0
        return int(v)
    s = re.sub(r"\[.*?\]", "", str(v))  # buang penanda catatan kaki
    s = re.sub(r"[^\d]", "", s)
    return int(s) if s else None


def main():
    html = requests.get(URL, headers={"User-Agent": "ssk-history-research/1.0"}, timeout=60).text
    # pisahkan per edisi lewat judul h2 tahun
    parts = re.split(r'<h2[^>]*>\s*(?:<span[^>]*>)?\s*(20\d\d)\s*(?:</span>)?\s*</h2>', html)
    rows = []
    for i in range(1, len(parts) - 1, 2):
        year, body = int(parts[i]), parts[i + 1]
        for t in pd.read_html(io.StringIO(body)):
            cols = [" ".join(map(str, c)) if isinstance(c, tuple) else str(c) for c in t.columns]
            if not any("rank" in c.lower() for c in cols) or not any("vote" in c.lower() for c in cols):
                continue
            t.columns = cols
            rank_c = next(c for c in cols if "rank" in c.lower())
            name_c = next(c for c in cols if c.lower().startswith("name"))
            vote_c = next(c for c in cols if "vote" in c.lower())
            prelim = [c for c in cols if "preliminary" in c.lower()]
            for _, r in t.iterrows():
                rk = str(r[rank_c]).strip()
                if not re.fullmatch(r"\d+|nr", rk):
                    continue
                row = {"tahun": year, "peringkat": rk, "nama": str(r[name_c]).strip(), "suara": num(r[vote_c])}
                if year == 2024 and prelim:
                    # urutan kolom: Second preliminary (vote, rank), First preliminary (vote, rank)
                    sec = [c for c in prelim if "second" in c.lower()]
                    fst = [c for c in prelim if "first" in c.lower()]
                    row.update({"sementara2_suara": num(r[sec[0]]), "sementara2_peringkat": num(r[sec[1]]),
                                "sementara1_suara": num(r[fst[0]]), "sementara1_peringkat": num(r[fst[1]])})
                rows.append(row)
    df = pd.DataFrame(rows).drop_duplicates(subset=["tahun", "peringkat", "nama"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(df.groupby("tahun").agg(n=("nama", "size"), berperingkat=("suara", "count"), juara=("suara", "max")).to_string())
    if df.tahun.nunique() < 7:
        sys.exit("edisi kurang dari 7 — struktur halaman berubah?")


if __name__ == "__main__":
    main()
