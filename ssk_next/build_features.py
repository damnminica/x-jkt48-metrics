"""Fitur per member untuk model zona 24 besar SSK berikutnya.

Pakai: uv run --python 3.12 --with pandas==2.2.3 --with openpyxl==3.1.5 python ssk_next/build_features.py
Masukan:
  datasets/ssk2024.xlsx                     kandidat SSK 2024 (peringkat 1–24 / Unrank, status kini)
  ssk_next/data/ssk_history.csv             suara final 2024 (+ riwayat 2014–2019) dari Wikipedia (fetch_history.py)
  data_vps/ssk2024/job_ssk2024.json         43 member yang ditarik untuk periode SSK 2024 (handle)
  data_vps/ssk2024/member/<handle>_v2.json  tweet member 16 Des 2023 – 1 Jan 2025
  data_vps/ssk2024/mention/mention__<key>.jsonl  mention fans (id akun di-hash)
  data_vps/<handle>_v2.json                 tweet member setahun terakhir (full1, 20 Okt 2025 – 22 Okt 2026)
  members.csv                               roster kini (58 member, generasi, tim)
  ssk_next/data/mentions_daily_kini.csv     mention harian per member (Sheets dashboard harian; fetch_mentions_sheet.py)
Keluaran: ssk_next/fitur_member.csv, ssk_next/data/mention2024_jendela.csv

Mention (fans menyebut @member, tanpa reply/RT — query sama di 2024 dan kini):
  ukuran = "akun-hari": jumlah akun unik per hari, dijumlah selama 19 hari, MINUS hari puncak (mengurangi efek
  ulang tahun/event satu hari), log10(+1). Kini: 26 Okt – 13 Nov 2026 (19 hari lengkap untuk 50 member).
  2024: 13 jendela 19 hari berurutan di masa pra-voting (17 Des 2023 – 19 Agu 2024), dihitung dengan cara sama.

Jendela:
  W24  = pra-voting SSK 2024: 17 Des 2023 – 31 Agu 2024 (sebelum voting; analog "sekarang", SSK berikut belum dibuka)
  Wnow = 22 Okt 2025 – (waktu tarik − 14 hari) — like baru dianggap matang setelah 14 hari
Metrik utama (ditetapkan sebelum melihat hasil, sesuai rencana conversion 2026-10-23):
  basis fans inti = median like per post milik sendiri (Original + Quote), skala log10.
Sebaran like (versi 5.2) = log10((p90 like + 1) / (median like + 1)): seberapa jauh post terlaris di atas post biasa.
  Tinggi = like ditopang sesekali post viral (pengunjung), rendah = like stabil dari fans inti.
Hiatus: hanya ditandai (Feni: Agu 2025 – Sep 2026, info user). Post selama hiatus TETAP dipakai, karena data X
  menunjukkan Feni tetap posting selama periode itu (verifikasi independen 2026-11-15). < 10 post → metrik kosong.
"""
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "fitur_member.csv"
W24 = (datetime(2023, 12, 17, tzinfo=timezone.utc), datetime(2024, 9, 1, tzinfo=timezone.utc))
NOW_START = datetime(2025, 10, 22, tzinfo=timezone.utc)
MATURE = timedelta(days=14)
HIATUS = {"Feni Fitriyanti": (datetime(2025, 8, 1, tzinfo=timezone.utc), datetime(2026, 10, 1, tzinfo=timezone.utc))}
HIATUS_EXCLUDE = False  # True = buang post selama hiatus (versi pertama)
OWN = {"Original", "Quote"}
MIN_POSTS = 10


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def q(vals, p):
    v = sorted(vals)
    if not v:
        return None
    k = (len(v) - 1) * p
    lo, hi = math.floor(k), math.ceil(k)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def post_stats(path, start, end, hiatus=None, prefix=""):
    d = json.loads(path.read_text(encoding="utf-8"))
    tw = d["tweets"].values() if isinstance(d["tweets"], dict) else d["tweets"]
    if end is None:  # sampai waktu tarik − 14 hari
        end = ts(d["fetched_at"]) - MATURE
    rows, first = [], None
    for t in tw:
        c = ts(t["created_at"])
        if not (start <= c < end) or t.get("kind") not in OWN:
            continue
        if hiatus and hiatus[0] <= c < hiatus[1]:
            continue
        rows.append(t["metrics"])
        first = c if first is None or c < first else first
    if first is not None and first > start + timedelta(days=30):  # baru debut / mulai posting di tengah jendela
        start = first
    likes = [m.get("likes") or 0 for m in rows]
    views = [m.get("views") or 0 for m in rows]
    rts = [m.get("retweets") or 0 for m in rows]
    months = max((end - start).days / 30.44, 1e-9)
    if hiatus:
        months -= max(0, (min(hiatus[1], end) - max(hiatus[0], start)).days) / 30.44
    ok = len(rows) >= MIN_POSTS
    f = lambda v: round(math.log10(v + 1), 4) if (ok and v is not None) else None  # noqa: E731
    return {f"{prefix}n_post": len(rows), f"{prefix}post_per_bulan": round(len(rows) / max(months, 1 / 30.44), 2),
            f"{prefix}log_post_per_bulan": round(math.log10(len(rows) / max(months, 1 / 30.44) + 1), 4) if ok else None,
            f"{prefix}log_med_like": f(q(likes, 0.5)), f"{prefix}log_p10_like": f(q(likes, 0.1)),
            f"{prefix}log_med_view": f(q(views, 0.5)), f"{prefix}log_med_rt": f(q(rts, 0.5)),
            f"{prefix}log_sebaran_like": (round(math.log10((q(likes, 0.9) + 1) / (q(likes, 0.5) + 1)), 4) if ok else None),
            f"{prefix}med_like": q(likes, 0.5) if ok else None,
            f"{prefix}profil_follower": d.get("profile", {}).get("followers_count"),
            f"{prefix}waktu_tarik": d.get("fetched_at")}


def mention_stats(path):
    fans, fb, last = set(), set(), {}
    for line in path.open(encoding="utf-8"):  # versi terakhir per id (duplikat dari jendela dipecah & reklasifikasi fanbase)
        r = json.loads(line)
        last[r["id"]] = r
    ids = set()
    for r in last.values():
        c = ts(r["created_at"])
        if not (W24[0] <= c < W24[1]):
            continue
        ids.add(r["id"])
        if r["author_type"] == "lain":
            fans.add(r["author_key"])
        elif r["author_type"] == "fanbase":
            fb.add(r["author_key"])
    return {"m24_mention": len(ids), "m24_fans_unik": len(fans), "m24_fanbase_unik": len(fb),
            "m24_log_fans_unik": round(math.log10(len(fans) + 1), 4)}


MEN_NOW = ("2026-10-26", "2026-11-13")
MEN_WIN_DAYS = 19
WIB = timezone(timedelta(hours=7))


def mention_windows_2024(job):
    """Akun-hari (dipangkas hari puncak) per member untuk 13 jendela 19 hari pra-voting 2024."""
    km = {m["key"]: m["nama"] for m in job["members"]}
    daily = {}
    for p in sorted((ROOT / "data_vps" / "ssk2024" / "mention").glob("mention__*.jsonl")):
        key = p.name[len("mention__"):-len(".jsonl")]
        last = {}  # satu baris per id tweet, versi terakhir (reclass_fanbase.py menambah baris ulang bagi akun fanbase)
        for line in p.open(encoding="utf-8"):
            r = json.loads(line)
            last[r["id"]] = r
        day = {}
        for r in last.values():
            if r.get("kind") == "Repost":
                continue
            dd = ts(r["created_at"]).astimezone(WIB).date()
            day.setdefault(dd, set()).add(r["author_key"])
        daily[km[key]] = {dd: len(a) for dd, a in day.items()}
    rows, w0, k = [], W24[0].date(), 0
    while w0 + timedelta(days=MEN_WIN_DAYS) <= W24[1].date():
        days = [w0 + timedelta(days=i) for i in range(MEN_WIN_DAYS)]
        for nm, dct in daily.items():
            v = [dct.get(dd, 0) for dd in days]
            rows.append({"nama": nm, "jendela": k, "mulai": str(w0), "akun_hari": sum(v),
                         "akun_hari_pangkas": sum(v) - max(v), "log_akun_hari_pangkas": round(math.log10(sum(v) - max(v) + 1), 4)})
        w0 += timedelta(days=MEN_WIN_DAYS)
        k += 1
    return pd.DataFrame(rows)


def mention_now():
    d = pd.read_csv(Path(__file__).resolve().parent / "data" / "mentions_daily_kini.csv")
    d = d[(d.date >= MEN_NOW[0]) & (d.date <= MEN_NOW[1])].drop_duplicates(["date", "handle"], keep="last")
    g = d.groupby("handle").agg(mnow_hari=("date", "nunique"), mnow_akun_hari=("unique_authors", "sum"),
                                mnow_puncak=("unique_authors", "max"), mnow_mention=("mentions", "sum"))
    g["mnow_akun_hari_pangkas"] = g.mnow_akun_hari - g.mnow_puncak
    g["mnow_porsi_hari_puncak"] = (g.mnow_puncak / g.mnow_akun_hari).round(3)
    g["mnow_log_akun_hari_pangkas"] = np.log10(g.mnow_akun_hari_pangkas + 1).round(4)
    return g


def main():
    hist = pd.read_csv(Path(__file__).resolve().parent / "data" / "ssk_history.csv")
    v24 = hist[hist.tahun == 2024].set_index("nama")
    cand = pd.read_excel(ROOT / "datasets" / "ssk2024.xlsx")
    cand = cand.rename(columns={"Member": "nama", "Status": "status_kini_2026", "Rank": "rank_2024"})
    job = json.loads((ROOT / "data_vps" / "ssk2024" / "job_ssk2024.json").read_text(encoding="utf-8"))
    jm = {m["nama"]: m for m in job["members"]}
    roster = pd.read_csv(ROOT / "members.csv")
    rows = {}
    for _, c in cand.iterrows():
        nm = c.nama.strip()
        rk = c.rank_2024 if isinstance(c.rank_2024, int) else None
        rows[nm] = {"nama": nm, "kandidat_2024": 1, "rank_2024": rk,
                    "suara_2024": int(v24.loc[nm, "suara"]) if rk else None,
                    "sementara1_rank_2024": v24.loc[nm, "sementara1_peringkat"] if nm in v24.index else None,
                    "sementara2_rank_2024": v24.loc[nm, "sementara2_peringkat"] if nm in v24.index else None,
                    "status_2026_xlsx": c.status_kini_2026}
        if rk:
            assert int(v24.loc[nm, "peringkat"]) == rk, nm
    assert sum(1 for r in rows.values() if r["rank_2024"]) == 24
    for _, m in roster.iterrows():
        r = rows.setdefault(m.nama, {"nama": m.nama, "kandidat_2024": 0, "rank_2024": None, "suara_2024": None})
        hx = m.handle_x if isinstance(m.handle_x, str) and m.handle_x.strip() and "belum" not in m.handle_x else None
        r.update({"panggilan": m.panggilan, "aktif_kini": 1, "tim": m.tim, "generasi": m.generasi,
                  "handle_kini": hx,
                  "follower_kini": m.follower if not pd.isna(m.follower) else None})
    for nm, r in rows.items():
        r.setdefault("aktif_kini", 0)
        if nm in jm:
            j = jm[nm]
            r["ada_data_x_2024"] = 1
            r.update(post_stats(ROOT / "data_vps" / "ssk2024" / "member" / f"{j['handle']}_v2.json", *W24, prefix="x24_"))
            r.update(mention_stats(ROOT / "data_vps" / "ssk2024" / "mention" / f"mention__{j['key']}.jsonl"))
        else:
            r["ada_data_x_2024"] = 0
        h = r.get("handle_kini")
        p = ROOT / "data_vps" / f"{h}_v2.json" if h else None
        if p and p.exists():
            r["ada_data_x_kini"] = 1
            r["hiatus_dibuang"] = ("Agu 2025–Sep 2026" + (" (post dibuang)" if HIATUS_EXCLUDE else " (post tetap dipakai)")) if nm in HIATUS else ""
            r.update(post_stats(p, NOW_START, None, hiatus=HIATUS.get(nm) if HIATUS_EXCLUDE else None, prefix="xnow_"))
        else:
            r["ada_data_x_kini"] = 0
    df = pd.DataFrame(rows.values())
    mn = mention_now()
    df = df.merge(mn, left_on="handle_kini", right_index=True, how="left")
    bad = df[(df.ada_data_x_kini == 1) & (df.mnow_hari != MEN_WIN_DAYS)]
    assert bad.empty, f"mention kini tidak lengkap: {bad.nama.tolist()}"
    mw = mention_windows_2024(job)
    mw.to_csv(Path(__file__).resolve().parent / "data" / "mention2024_jendela.csv", index=False)
    df.to_csv(OUT, index=False)
    print(f"mention kini: {int(df.mnow_hari.notna().sum())} member x {MEN_WIN_DAYS} hari; 2024: {mw.jendela.nunique()} jendela x "
          f"{mw.nama.nunique()} member")
    print(f"{len(df)} orang | kandidat 2024 {int(df.kandidat_2024.sum())} (data X 2024: {int(df.ada_data_x_2024.sum())}) | "
          f"aktif kini {int(df.aktif_kini.sum())} (data X kini: {int(df.ada_data_x_kini.sum())})")
    print("aktif kini & kandidat 2024:", int(((df.aktif_kini == 1) & (df.kandidat_2024 == 1)).sum()),
          "| baru sejak 2024:", int(((df.aktif_kini == 1) & (df.kandidat_2024 == 0)).sum()))
    print("metrik x24 kosong (<10 post):", df[(df.ada_data_x_2024 == 1) & df.x24_log_med_like.isna()].nama.tolist())
    print("metrik xnow kosong:", df[(df.ada_data_x_kini == 1) & df.xnow_log_med_like.isna()].nama.tolist())
    print("kandidat 2024 tanpa data X 2024:", df[(df.kandidat_2024 == 1) & (df.ada_data_x_2024 == 0)].nama.tolist())


if __name__ == "__main__":
    main()
