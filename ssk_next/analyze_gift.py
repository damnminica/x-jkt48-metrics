"""Telaah data live & gift 2026 terhadap SSK 2024 dan model zona 24 (v2: memakai data PER LIVE).

Sumber: situs fanmade jkt48.preset.id/member-stats (dikonfirmasi user 2026-11-19).
  data/riwayat_live_2026.csv  — 5.943 live (member, mulai/selesai, platform, durasi, gift_idr, gift_events)
  data/rekap_live_gift_2026.csv — rekap per member; hasil agregat riwayat (dicek: cocok persis)
Info user: gift Showroom sudah dirata-rata ke IDR oleh situs; live bareng = live trial perdana (diabaikan,
  dan di data memang room terpisah dengan gift masing-masing → tidak ada hitung ganda); live tanpa durasi =
  kemungkinan gagal tertangkap situs.

Temuan cakupan (dari data per live):
  - gift baru tercatat sejak 19 Jul 2026 ±19.30 WIB (sebelumnya hampir semua 0);
  - 29–30 Jul 2026 semua live bergift 0 → gangguan pencatatan, dibuang;
  - durasi tidak tercatat sejak 2 Okt 2026 → gift per jam hanya pada 19 Jul–1 Okt.
Jendela gift W = 19 Jul 2026 19.30 WIB – akhir data, tanpa 29–30 Jul.

Pertanyaan: apakah gift (dinormalisasi per live) "ingat" siapa yang masuk 24 besar SSK 2024, secara umum dan
DI DALAM generasi; apakah menambah informasi di atas X; seberapa stabil; bagaimana posisinya terhadap model kini.
Keluaran: hasil/fitur_gift.csv, hasil/gift_vs_model.csv, hasil/gift_dalam_kohort.csv, hasil/gift_ringkasan.json
Catatan: telaah ini memakai RATA-RATA gift per live (z_gift_per_live_dalam_kohort); model v4 memakai MEDIAN setara IDN
(kolom z_gift_dalam_kohort di prediksi_zona24.csv). "peluang model" di sini = peluang tanpa gift (versi 3).
Pakai: uv run --python 3.12 --with numpy==2.1.3 --with scipy==1.14.1 --with pandas==2.2.3 python ssk_next/analyze_gift.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats

from model_zona24 import ANNOUNCED_GRAD  # satu sumber daftar member yang umumkan lulus (nama lengkap)

HERE = Path(__file__).resolve().parent
OUT = HERE / "hasil"
CUT = np.log10(26947)
TZ = "UTC+07:00"
W0 = pd.Timestamp("2026-07-19 19:30", tz=TZ)
OUTAGE = ("2026-07-29", "2026-07-30")
DUR_END = pd.Timestamp("2026-10-02 00:00", tz=TZ)
SPLIT = pd.Timestamp("2026-09-19 00:00", tz=TZ)
MIN_LIVE = 5
GEN14_NO_X = ("Sona", "Ralyne", "Carissa", "Jazzy", "Bella", "Maxine", "Fera", "Fahira")
rng = np.random.default_rng(20261119)
NB = 4000
NPERM = 4000


# ---------------------------------------------------------------- data
def load_lives():
    L = pd.read_csv(HERE / "data" / "riwayat_live_2026.csv", encoding="utf-8-sig")
    L["mulai"] = pd.to_datetime(L.mulai_wib)
    L["tgl"] = L.mulai.dt.strftime("%Y-%m-%d")
    L["di_jendela"] = (L.mulai >= W0) & ~L.tgl.isin(OUTAGE)
    return L


def check_rekap(L):
    R = pd.read_csv(HERE / "data" / "rekap_live_gift_2026.csv", skipinitialspace=True)
    R.columns = [c.strip() for c in R.columns]
    R["gift"] = R.gift_idr.map(lambda s: 0.0 if str(s).strip() in ("-", "") else float(str(s).replace(",", "")))
    a = L.groupby("member").agg(n=("id", "size"), g=("gift_idr", "sum"), ev=("gift_events", "sum"))
    c = R.set_index("member").join(a)
    return {"selisih_jumlah_live": int((c.total_live != c.n).sum()), "selisih_gift": int(((c.gift - c.g).abs() > 1).sum()),
            "selisih_event": int((c.gift_events != c.ev).sum()), "generasi": R.set_index("member").generasi.to_dict(),
            "status": R.set_index("member").status.to_dict()}


def coverage(L):
    d = L[L.mulai >= "2026-07-01"].groupby("tgl").agg(n=("id", "size"))
    before = L[L.mulai < W0]
    inw = L[L.di_jendela]
    return {
        "awal_jendela": str(W0), "hari_gangguan_dibuang": list(OUTAGE),
        "porsi_live_bergift_sebelum_jendela": round(float((before.gift_idr > 0).mean()), 4),
        "porsi_live_bergift_di_jendela": round(float((inw.gift_idr > 0).mean()), 4),
        "live_di_jendela": int(len(inw)), "gift_di_jendela": float(inw.gift_idr.sum()),
        "gift_sebelum_jendela": float(before.gift_idr.sum()),
        "porsi_tanpa_durasi_sebelum_2okt": round(float(L[L.mulai < DUR_END].durasi_detik.isna().mean()), 4),
        "porsi_tanpa_durasi_sejak_2okt": round(float(L[L.mulai >= DUR_END].durasi_detik.isna().mean()), 4),
        "live_per_hari_14_25_okt": d.loc["2026-10-14":"2026-10-25"].n.to_dict(),
        "baris_ganda_member_waktu_sama_di_jendela": int(L[L.di_jendela].duplicated(["member", "mulai_wib"]).sum()),
    }


def features(L, gen):
    w = L[L.di_jendela]
    wd = w[w.mulai < DUR_END]
    g = w.groupby("member").agg(n_live_W=("id", "size"), gift_W=("gift_idr", "sum"), event_W=("gift_events", "sum"),
                                live_terakhir=("mulai", "max"))
    g["n_idn_W"] = w[w.platform == "IDN"].groupby("member").size()
    g["gift_idn_W"] = w[w.platform == "IDN"].groupby("member").gift_idr.sum()
    g["n_sr_W"] = w[w.platform == "SHOWROOM"].groupby("member").size()
    dd = wd[wd.durasi_detik.notna()].groupby("member").agg(jam=("durasi_detik", lambda s: s.sum() / 3600), gift_dur=("gift_idr", "sum"))
    g = g.join(dd)
    for h, msk in (("a", w.mulai < SPLIT), ("b", w.mulai >= SPLIT)):
        s = w[msk].groupby("member").agg(n=("id", "size"), gi=("gift_idr", "sum"))
        g[f"gpl_{h}"] = (s.gi / s.n).where(s.n >= 3)
    g = g.fillna({"n_idn_W": 0, "gift_idn_W": 0, "n_sr_W": 0})
    g["gift_per_live"] = g.gift_W / g.n_live_W
    g["gift_idn_per_live"] = (g.gift_idn_W / g.n_idn_W).where(g.n_idn_W >= MIN_LIVE)
    g["gift_per_jam"] = (g.gift_dur / g.jam).where(g.jam >= 3)
    g["porsi_showroom_W"] = g.n_sr_W / g.n_live_W
    for c in ("gift_W", "gift_per_live", "gift_idn_per_live", "gift_per_jam", "gpl_a", "gpl_b"):
        g[f"log_{c}"] = np.log10(g[c] + 1)
    g["cakupan_lemah"] = (g.n_live_W < MIN_LIVE).astype(int)
    g = g.reset_index()
    g["gen"] = g.member.map(gen).str.extract(r"(\d+)", expand=False).astype(float)
    return g


# ---------------------------------------------------------------- statistik
def auc(score, lab):
    s, l = np.asarray(score, float), np.asarray(lab, int)
    pos, neg = s[l == 1], s[l == 0]
    if len(pos) == 0 or len(neg) == 0:
        return np.nan
    return float((np.sum(pos[:, None] > neg[None, :]) + 0.5 * np.sum(pos[:, None] == neg[None, :])) / (len(pos) * len(neg)))


def auc_strata(v, lab, grp):
    num, den = 0.0, 0
    for k in np.unique(grp):
        m = grp == k
        pos, neg = v[m & (lab == 1)], v[m & (lab == 0)]
        num += np.sum(pos[:, None] > neg[None, :]) + 0.5 * np.sum(pos[:, None] == neg[None, :])
        den += len(pos) * len(neg)
    return num / den if den else np.nan


def perm_strata(v, lab, grp, n=NPERM):
    a0 = auc_strata(v, lab, grp)
    null = np.empty(n)
    idx = [np.where(grp == k)[0] for k in np.unique(grp)]
    for t in range(n):
        lp = lab.copy()
        for ii in idx:
            lp[ii] = rng.permutation(lp[ii])
        null[t] = auc_strata(v, lp, grp)
    return float(a0), float(np.mean(null >= a0 - 1e-12))


def boot_ci(f, n, nb=NB, strata=None):
    vals = []
    for _ in range(nb):
        if strata is None:
            i = rng.integers(0, n, n)
        else:
            i = np.concatenate([rng.choice(np.where(strata == k)[0], (strata == k).sum()) for k in np.unique(strata)])
        try:
            vals.append(f(i))
        except Exception:
            pass
    v = np.array(vals, float)
    v = v[np.isfinite(v)]
    return [round(float(np.quantile(v, 0.025)), 3), round(float(np.quantile(v, 0.975)), 3)] if len(v) > 50 else [np.nan, np.nan]


def spear(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    if len(a) < 4 or np.std(a) == 0 or np.std(b) == 0:
        return np.nan
    return float(stats.spearmanr(a, b).correlation)


def partial_spear(a, b, ctrl):
    """Spearman parsial: korelasi residu peringkat a dan b setelah regresi pada kontrol."""
    ra, rb = stats.rankdata(a), stats.rankdata(b)
    C = np.column_stack([np.ones(len(a))] + [np.asarray(c, float) for c in ctrl])
    ea = ra - C @ np.linalg.lstsq(C, ra, rcond=None)[0]
    eb = rb - C @ np.linalg.lstsq(C, rb, rcond=None)[0]
    return float(np.corrcoef(ea, eb)[0, 1])


def tobit_nll(theta, X, y, cens):
    beta, s = theta[:-1], np.exp(theta[-1])
    mu = X @ beta
    return -np.where(cens == 0, stats.norm.logpdf(y, mu, s), stats.norm.logcdf((CUT - mu) / s)).sum()


def tobit(X, y, cens):
    y0 = np.where(cens == 0, y, CUT - 0.2)
    b0 = np.linalg.lstsq(X, y0, rcond=None)[0]
    r = optimize.minimize(tobit_nll, np.r_[b0, np.log(np.std(y0 - X @ b0) + 1e-3)], args=(X, y, cens), method="BFGS")
    return r.x, -r.fun


def loo(X, y, cens):
    out = np.empty(len(y))
    for i in range(len(y)):
        m = np.arange(len(y)) != i
        out[i] = X[i] @ tobit(X[m], y[m], cens[m])[0][:-1]
    return out


def z(v):
    v = np.asarray(v, float)
    return (v - v.mean()) / v.std(ddof=1)


# ---------------------------------------------------------------- uji
SIG = {  # nama → kolom
    "gift_per_live": "log_gift_per_live", "gift_total_W": "log_gift_W", "gift_idn_per_live": "log_gift_idn_per_live",
    "gift_per_jam (19 Jul–1 Okt)": "log_gift_per_jam", "jumlah_live_W": "n_live_W",
    "like_X_kini": "xnow_log_med_like", "like_X_2024": "x24_log_med_like", "mention_X_kini": "mnow_log_akun_hari_pangkas",
}


def test_2024(S):
    S = S.reset_index(drop=True)
    lab = S.ranked24.to_numpy()
    kohort = np.where(S.generasi <= 9, 9, S.generasi).astype(int)
    r = {"n": len(S), "masuk24": int(lab.sum()), "member": S.member.tolist(),
         "pasangan_dalam_generasi": int(sum(((kohort == k) & (lab == 1)).sum() * ((kohort == k) & (lab == 0)).sum() for k in np.unique(kohort))),
         "auc_senioritas_saja": round(auc(-S.generasi.to_numpy(float), lab), 3), "sinyal": {}}
    for nm, c in SIG.items():
        v = S[c].to_numpy(float)
        ok = np.isfinite(v)
        a0, p = perm_strata(v[ok], lab[ok], kohort[ok])
        r["sinyal"][nm] = {"n": int(ok.sum()), "auc_semua": round(auc(v[ok], lab[ok]), 3),
                           "auc_dalam_generasi": round(a0, 3), "p_permutasi_dalam_generasi": round(p, 4),
                           "ci95_dalam_generasi": boot_ci(lambda i, v=v[ok], l=lab[ok], k=kohort[ok]: auc_strata(v[i], l[i], k[i]),
                                                          int(ok.sum()), nb=2000, strata=kohort[ok])}
    g, lk = S.log_gift_per_live.to_numpy(), S.xnow_log_med_like.to_numpy()
    r["selisih_auc_dalam_generasi_giftPerLive_minus_likeXkini"] = {
        "nilai": round(auc_strata(g, lab, kohort) - auc_strata(lk, lab, kohort), 3),
        "ci95": boot_ci(lambda i: auc_strata(g[i], lab[i], kohort[i]) - auc_strata(lk[i], lab[i], kohort[i]), len(S), nb=2000, strata=kohort)}
    rk = S.selisih_log10_suara_vs_X.notna().to_numpy()
    e, gg, gn = S.selisih_log10_suara_vs_X.to_numpy()[rk], g[rk], S.generasi.to_numpy(float)[rk]
    r["residu2024_vs_gift_per_live"] = {"n": int(rk.sum()), "spearman": round(spear(gg, e), 3),
                                        "ci95": boot_ci(lambda i: spear(gg[i], e[i]), int(rk.sum())),
                                        "spearman_parsial_kontrol_generasi": round(partial_spear(gg, e, [gn]), 3)}
    y = np.where(lab == 1, np.log10(S.suara_2024.to_numpy(float)), np.nan)
    cens = 1 - lab
    muda = (S.generasi >= 10).to_numpy(float)
    one = np.ones(len(S))
    M = {
        "likeX2024": np.column_stack([one, z(S.x24_log_med_like)]),
        "likeX2024+gift": np.column_stack([one, z(S.x24_log_med_like), z(g)]),
        "likeX2024+muda": np.column_stack([one, z(S.x24_log_med_like), muda]),
        "likeX2024+muda+gift": np.column_stack([one, z(S.x24_log_med_like), muda, z(g)]),
        "likeXkini+muda": np.column_stack([one, z(S.xnow_log_med_like), muda]),
        "likeXkini+muda+gift": np.column_stack([one, z(S.xnow_log_med_like), muda, z(g)]),
    }
    tob = {}
    for nm, X in M.items():
        th, ll = tobit(X, y, cens)
        lo = loo(X, y, cens)
        top = np.argsort(-lo)[:int(lab.sum())]
        tob[nm] = {"beta": np.round(th[:-1], 3).tolist(), "sigma": round(float(np.exp(th[-1])), 3), "loglik": round(float(ll), 2),
                   "loo_auc": round(auc(lo, lab), 3), "loo_tebakan_benar": int(lab[top].sum()), "dari": int(lab.sum())}
    for a, b in (("likeX2024", "likeX2024+gift"), ("likeX2024+muda", "likeX2024+muda+gift"), ("likeXkini+muda", "likeXkini+muda+gift")):
        lr = 2 * (tob[b]["loglik"] - tob[a]["loglik"])
        tob[f"LR_{b}_vs_{a}"] = {"LR": round(lr, 2), "p": round(float(stats.chi2.sf(max(lr, 0), 1)), 4)}
    lrs = []
    for i in range(len(S)):
        m = np.arange(len(S)) != i
        lrs.append(2 * (tobit(M["likeX2024+muda+gift"][m], y[m], cens[m])[1] - tobit(M["likeX2024+muda"][m], y[m], cens[m])[1]))
    tob["LR_muda+gift_buang_satu"] = {"min": round(float(min(lrs)), 2), "maks": round(float(max(lrs)), 2),
                                      "member_paling_berpengaruh": S.member.iloc[int(np.argmin(lrs))]}
    r["tobit"] = tob
    return r


def main():
    L = load_lives()
    chk = check_rekap(L)
    gen, status = chk.pop("generasi"), chk.pop("status")
    G = features(L, gen)
    G["status"] = G.member.map(status)
    G.to_csv(OUT / "fitur_gift.csv", index=False)

    f = pd.read_csv(HERE / "fitur_member.csv").assign(member=lambda d: d.panggilan.fillna(""))
    announced = tuple(f.loc[f.nama.isin(ANNOUNCED_GRAD), "member"])  # panggilan; v4.1: Indah, Lily, Nachia
    p = pd.read_csv(OUT / "prediksi_zona24.csv")
    if "peluang_24_tanpa_gift" in p.columns:  # model v4 sudah memuat gift → bandingkan dengan versi tanpa gift (hindari melingkar)
        p = p.assign(peluang_24_jika_ikut=p.peluang_24_tanpa_gift)
    p = p[["nama", "peluang_24_jika_ikut", "peluang_24_min", "peluang_24_maks", "z_like_kini", "z_mention_kini"]]
    bt = pd.read_csv(OUT / "backtest_2024.csv")[["nama", "selisih_log10_suara_vs_X"]]
    m = f.merge(G.drop(columns=["gen", "status"]), on="member", how="left").merge(bt, on="nama", how="left").merge(p, on="nama", how="left")
    m["ranked24"] = m.rank_2024.notna().astype(int)

    res = {"cek_rekap_vs_riwayat": chk, "cakupan": coverage(L)}
    st = G[(G.cakupan_lemah == 0) & G.gpl_a.notna() & G.gpl_b.notna()]
    a_, b_ = st.log_gpl_a.to_numpy(), st.log_gpl_b.to_numpy()
    res["stabilitas_gift_per_live"] = {"n": len(st), "spearman_paruh_awal_vs_akhir": round(spear(a_, b_), 3),
                                       "ci95": boot_ci(lambda i: spear(a_[i], b_[i]), len(st)), "batas_paruh": str(SPLIT)}

    base = m[(m.kandidat_2024 == 1) & (m.aktif_kini == 1) & (m.ada_data_x_2024 == 1) & m.n_live_W.notna()]
    res["uji_2024"] = {
        "bersih": test_2024(base[base.cakupan_lemah == 0]),
        "bersih_tanpa_umumkan_lulus": test_2024(base[(base.cakupan_lemah == 0) & ~base.member.isin(announced)]),
    }
    res["dikeluarkan_cakupan_lemah"] = sorted(set(m[(m.kandidat_2024 == 1) & (m.aktif_kini == 1) & (m.ada_data_x_2024 == 1)].member)
                                              - set(base[base.cakupan_lemah == 0].member))

    P = m[m.peluang_24_jika_ikut.notna() & (m.cakupan_lemah == 0)].copy()
    kini = {"n": len(P)}
    for nm, c in (("like_X_kini", "xnow_log_med_like"), ("mention_X_kini", "mnow_log_akun_hari_pangkas"),
                  ("peluang_model", "peluang_24_jika_ikut"), ("jumlah_live_W", "n_live_W")):
        a, b = P.log_gift_per_live.to_numpy(), P[c].to_numpy(float)
        kini[nm] = {"spearman": round(spear(a, b), 3), "ci95": boot_ci(lambda i, a=a, b=b: spear(a[i], b[i]), len(a)),
                    "spearman_parsial_kontrol_generasi": round(partial_spear(a, b, [P.generasi.to_numpy(float)]), 3)}
    res["kini_pool_model"] = kini

    act = m[(m.aktif_kini == 1) & m.n_live_W.notna()].copy()
    gnum = act.generasi.where(~act.member.isin(GEN14_NO_X), 14)
    act["kohort"] = np.where(gnum <= 9, "gen ≤9", "gen " + gnum.astype(int).astype(str))
    act["ada_di_model"] = act.peluang_24_jika_ikut.notna().astype(int)
    ok = act.cakupan_lemah == 0
    act.loc[ok, "z_gift_per_live_dalam_kohort"] = act[ok].groupby("kohort").log_gift_per_live.transform(lambda v: (v - v.mean()) / v.std(ddof=1))
    act["urut_gift_per_live"] = act.gift_per_live.rank(ascending=False, method="min")
    cols = ["member", "kohort", "rank_2024", "suara_2024", "n_live_W", "porsi_showroom_W", "gift_W", "gift_per_live", "gift_idn_per_live",
            "gift_per_jam", "z_gift_per_live_dalam_kohort", "urut_gift_per_live", "peluang_24_jika_ikut", "ada_di_model", "cakupan_lemah",
            "selisih_log10_suara_vs_X", "z_like_kini", "z_mention_kini"]
    act[cols].sort_values("gift_per_live", ascending=False).to_csv(OUT / "gift_vs_model.csv", index=False)
    act[ok][["member", "kohort", "n_live_W", "gift_per_live", "z_gift_per_live_dalam_kohort", "peluang_24_jika_ikut", "rank_2024", "ada_di_model"]] \
        .sort_values(["kohort", "z_gift_per_live_dalam_kohort"], ascending=[True, False]).to_csv(OUT / "gift_dalam_kohort.csv", index=False)
    (OUT / "gift_ringkasan.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str))

    print(json.dumps({k: res[k] for k in ("cek_rekap_vs_riwayat", "cakupan", "stabilitas_gift_per_live", "dikeluarkan_cakupan_lemah")},
                     indent=1, ensure_ascii=False, default=str))
    for lab, r in res["uji_2024"].items():
        print(f"\n== {lab}: n={r['n']} masuk24={r['masuk24']} pasangan dalam generasi={r['pasangan_dalam_generasi']} senioritas={r['auc_senioritas_saja']}")
        for nm, s in r["sinyal"].items():
            print(f"  {nm:28s} n={s['n']:2d} AUC semua {s['auc_semua']:.3f} | dalam generasi {s['auc_dalam_generasi']:.3f} "
                  f"{s['ci95_dalam_generasi']} p={s['p_permutasi_dalam_generasi']}")
        print("  selisih dalam gen gift/live − like kini:", r["selisih_auc_dalam_generasi_giftPerLive_minus_likeXkini"])
        print("  residu:", r["residu2024_vs_gift_per_live"])
        for k, v in r["tobit"].items():
            print("  tobit", k, v)
    print("\nkini:", json.dumps(res["kini_pool_model"], ensure_ascii=False))


if __name__ == "__main__":
    main()
