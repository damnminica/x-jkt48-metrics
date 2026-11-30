"""Model zona 24 besar Senbatsu Sousenkyo (SSK) JKT48 berikutnya — versi 5 (28 Nov 2026).

Versi 5: keluarga gift kini DILATIH dengan gift pra-voting 2024 (1 Jan – 31 Agu 2024, data per live 2024–2026 dari
user: data/recap_live_2024_2026.csv) dan MERAMAL dengan gift 2026 penuh (1 Jan – akhir data), menggantikan jendela
19 Jul – Nov 2026. Gift mentah 2026 disetarakan ke skala 2024 lewat member yang punya data di kedua jendela.
Uraian versi 4/4.1 di bawah tetap berlaku untuk bagian lain (Lily umumkan lulus → tidak dihitung, 26 Nov 2026).

Pakai: uv run --python 3.12 --with numpy==2.1.3 --with scipy==1.14.1 --with pandas==2.2.3 python ssk_next/model_zona24.py
Masukan: ssk_next/fitur_member.csv (build_features.py), ssk_next/data/ssk_history.csv (fetch_history.py)
Keluaran: ssk_next/hasil/prediksi_zona24.csv, backtest_2024.csv, backtest_2024_gift.csv, riwayat_persistensi.csv,
          kalibrasi_lambda.csv, skenario.csv, umumkan_lulus.csv, tanpa_data_x.csv, ringkasan.json

Inti model:
  y = log10(suara final). Kekuatan X: log10(median like per post sendiri + 1) (Original+Quote) [metrik utama yang
  ditetapkan sebelum melihat hasil]; spesifikasi B (ditambahkan SETELAH melihat data 2024) menambah
  log10(post per bulan + 1): median like dan frekuensi post berkorelasi −0,79, dan pada median like yang sama member
  yang lebih sering posting bersuara sedikit lebih tinggi. Frekuensi post kini dipotong di rentang data 2024.
  1) Tobit di SSK 2024 (43 kandidat yang punya data X; 24 berperingkat, 19 tersensor di bawah suara #24 = 26.947):
       y = β0 + Σ βf·z_f + u,  u ~ N(0, σ²).  Uji leave-one-out (batas atas: X diukur di siklus yang sama).
  2) SSK berikutnya: y_next = β0 + Σ βf·z_f,next + λ·u_2024 + √(1−λ²)·σ·ε
       z_f,next  = kekuatan X saat pra-voting nanti, dari X kini (disetarakan ke skala 2024 lewat 37 member yang
                   ada di kedua periode) + perubahan acak. Perubahan 2024→2026 (±2 tahun) diskalakan ke
                   langkah ±1 tahun (STEP = 0,5): kappa^STEP, simpangan √STEP.
       u_2024    = suara 2024 di luar yang dijelaskan X. Tak berperingkat → diambil acak dari normal terpotong.
       λ         = porsi u_2024 yang terbawa. Dikalibrasi: dicari rentang λ yang membuat korelasi suara antar-SSK
                   (di antara member yang masuk 24 besar dua kali) sama dengan riwayat JKT48 untuk jarak ±3 tahun.
  3) Keikutsertaan: member yang mengumumkan lulus (Indah & Nachia Okt 2026; Lily 26 Nov 2026 — versi 4.1, info
     user) tidak dihitung dan dihitung sebagai
     "keluar" saat menghitung laju keluar kandidat 2024 (berperingkat vs tidak); laju itu dipakai untuk 1 tahun.
  3b) Mention fans (versi 3): "akun-hari" 19 hari (akun unik per hari, dijumlah, dikurangi hari puncak), kini
     26 Okt – 13 Nov 2026. Spesifikasi AM/BM = A/B + mention; dilatih per jendela 19 hari 2024 (13 jendela pra-voting),
     bootstrap memilih jendela acak. Transisi mention memakai langkah ±1/2,6 (jendela 2024 ±2,6 tahun lalu).
     Karena di 2024 like & mention hampir selalu searah (korelasi 0,84) dan jendela 2024 berada di masa kampanye,
     mention DIPERLAKUKAN SEBAGAI SKENARIO, bukan pengganti: hasil utama = rata-rata 8 skenario tanpa mention +
     8 skenario dengan mention, masing-masing dengan λ terkalibrasi sendiri. Zona "tegas" = sama di keduanya.
  4) Rata-rata skenario (spesifikasi A/B × penyetaraan dengan/tanpa peregangan sebaran × stabilitas X tunggal /
     per generasi [gen ≤ 12: regresi anchor gen ≤ 11; gen 13–14: naik seperti pola gen-12 2024→2026, separuhnya]).
     Zona dari peluang "jika ikut" rata-rata keluarga; kolom min–maks = rentang antar 18 skenario (λ diacak di
     dalamnya). Kolom λ=0 dan λ=0,8 = rata-rata keluarga dengan λ tetap.
  5) Versi 4 (19 Nov 2026) — KELUARGA KETIGA "senior + gift live" (model kini). Data per live dari situs fanmade
     jkt48.preset.id (dikirim user): gift baru tercatat sejak 19 Jul 2026 ±19.30 WIB; 29–30 Jul gangguan (dibuang).
     Fitur = log10 MEDIAN gift per live di jendela itu (tahan "paus"); gift tiap live dibagi median platformnya
     (Showroom ±2,7× IDN) lalu dikali median IDN → "setara IDN"; member dengan < 5 live di jendela = tanpa data.
     Gift hanya ada untuk 2026, jadi keluarga ini dilatih langsung pada suara 2024 dengan fitur yang diukur SEKARANG:
       y_2024 = β0 + β_s·senior(gen ≤ 9) + β_g·gift + u   (37 kandidat 2024 yang masih aktif & punya data gift)
     Tanpa kontrol senior, gift tidak menambah informasi (gift per live lebih tinggi di generasi muda); like/mention
     kini tidak menambah informasi setelah senior + gift (koefisien ≈ 0), jadi tidak dipakai di keluarga ini.
     Dua varian karena "level" gen 13–14 tidak teridentifikasi dari 2024: GK = z gift DI DALAM kohort (≤9, 10–11,
     12, 13, 14; rata-rata tiap generasi muda disetarakan; statistik kohort tanpa member yang umumkan lulus),
     GR = gift mentah (level apa adanya, distandarkan). Tanpa penyetaraan & transisi. Kalibrasi ke riwayat: λ = 0
     sudah lebih persisten daripada riwayat JKT48 → derau ramalan diperbesar dengan pengali c terkalibrasi.
     Hasil utama = rata-rata berbobot: X tanpa mention 3/8, X dengan mention 3/8, senior + gift 1/4 (bobot =
     penilaian: bukti gift lebih tipis — 37 kandidat, fitur diukur SESUDAH hasil, spesifikasi dipilih setelah melihat
     data); kolom kepekaan bobot 0 (= versi 3) dan 1/3. Zona "tegas" = sama di ketiga keluarga.
Delapan trainee tanpa akun X tidak masuk tabel utama; keluarga gift (tak butuh X) memberi perkiraan terpisah untuk
mereka (hasil/tanpa_data_x.csv). Seed 20261115.
"""
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats

HERE = Path(__file__).resolve().parent
OUT = HERE / "hasil"
SEED = 20261115
NSIM, NBOOT, NCAL, NLAM = 8_000, 1_000, 1_500, 1_500
STEP = 0.5  # langkah transisi X: (pra-voting berikut − jendela kini) / (jendela kini − jendela 2024) ≈ 1 / 2 tahun
STEP_MEN = 1 / 2.6  # jendela mention 2024 rata-rata ±2,6 tahun sebelum jendela kini
NSIM_SUB = 2_000  # sensitivitas pilihan jendela 2024 untuk mention
CUT = np.log10(26_947)  # suara peringkat 24 SSK 2024
GAP_YEARS = 3           # SSK 2024 (voting Sep–Des 2024) → SSK berikut, paling cepat voting ±2027
HORIZON = 1.0           # tahun dari sekarang (Nov 2026) sampai voting berikut — untuk peluang keluar
ANNOUNCED_GRAD = {"Indah Cahya": "umumkan lulus 9 Okt 2026 (Wikipedia; dikonfirmasi user 15 Nov 2026)",
                  "Nina Tutachia": "umumkan lulus 4 Okt 2026 (Wikipedia; dikonfirmasi user 15 Nov 2026)",
                  "Hillary Abigail": "umumkan akan segera lulus 26 Nov 2026 (info user 26 Nov 2026)"}
MEN = "mention"  # akun-hari mention 19 hari dipangkas hari puncak, log10 (lihat build_features.py)
SPECS = {"A": ["log_med_like"], "B": ["log_med_like", "log_post_per_bulan"],
         "AM": ["log_med_like", MEN], "BM": ["log_med_like", "log_post_per_bulan", MEN]}
# versi 5.2: sebaran like = log10((p90 like + 1)/(median like + 1)). Pada median like yang sama, like yang ditopang
# sesekali post viral (sebaran tinggi) = lebih banyak pengunjung, lebih sedikit fans inti → suara lebih kecil di 2024.
X_SPREAD = False  # versi 5.2 (True) memperbaiki uji 2024, tapi dipilih dari 12 variabel setelah melihat data, satu SSK,
#                   dan menggeser hasil besar (gen 13 ekstrapolasi) → keputusan user 30 Nov 2026: hanya pembanding
#                   (hasil True disimpan di hasil_v52/ dan dimuat make_report.py sebagai kolom kepekaan)
SPREAD = "log_sebaran_like"
if X_SPREAD:
    SPECS = {k: v + [SPREAD] for k, v in SPECS.items()}
X_FEATS = list(dict.fromkeys(f for v in SPECS.values() for f in v if f != MEN))  # fitur X non-mention
MAIN, OLD = ("AM", "BM"), ("A", "B")  # keluarga dengan / tanpa mention; hasil utama = rata-rata keduanya
NSIM_OLD = 4_000
# keluarga ketiga (versi 4): senior + gift live, dilatih dengan fitur kini. GS = senior saja (hanya untuk dekomposisi)
GIFT_SPECS = {"GK": "senior + gift dalam kohort", "GR": "senior + gift mentah"}
W_GIFT = 0.25  # bobot keluarga gift di hasil utama; X tanpa / dengan mention masing-masing (1 − W_GIFT) / 2
W_GIFT_ALT = (0.0, 1 / 3)  # kepekaan bobot
NSIM_G = 21_333  # 2 × 21.333 ≈ 42.667 = 1/3 dari 128.000 simulasi X → bobot 1/4 di tumpukan peringkat
# versi 5: data per live 2024–2026 (recap_live_2024_2026.csv, dikirim user 28 Nov 2026) → gift 2024 untuk melatih,
# gift 2026 penuh untuk meramal. Jendela 2024 = pra-voting (data mulai 1 Jan 2024; voting 1 Sep 2024).
GIFT24 = (pd.Timestamp("2024-01-01", tz="UTC+07:00"), pd.Timestamp("2024-09-01", tz="UTC+07:00"))
GIFTNOW = (pd.Timestamp("2026-01-01", tz="UTC+07:00"), pd.Timestamp("2026-12-31", tz="UTC+07:00"))
GIFT_MIN_LIVE = 5
# versi 5.1: efek kelangkaan. Member yang jarang live tampak lebih "ramai" per live (dukungan terkumpul di lebih
# sedikit live). (1) Generasi muda (gen ≥ 10) mendapat fitur frekuensi live (z log live/bulan dalam kohort) di
# keluarga gift; senior tidak (frekuensi mereka mencerminkan jadwal, dan statusnya sudah menentukan). Bobotnya
# diestimasi Tobit dari 2024. (2) Gift dari sedikit live kurang dipercaya: z gift ditarik ke rata-rata kohort
# dengan faktor n/(n + GIFT_SHRINK_K).
GIFT_FREQ = False  # diuji (5.1-frek): arah benar, akurasi 2024 tidak naik → hanya pembanding
GIFT_SHRINK_K = 10
TOL = 0.07  # toleransi kalibrasi persistensi
ZONES =[(0.9, "Sangat mungkin"), (0.7, "Cenderung masuk"), (0.3, "Persaingan ketat"), (0.1, "Perlu lonjakan"),
         (0.0, "Berat")]


def _nan_none(o):
    """NaN/inf → None secara rekursif (json.dumps standar menulis NaN yang bukan JSON sah)."""
    if isinstance(o, dict):
        return {k: _nan_none(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_nan_none(v) for v in o]
    if isinstance(o, (float, np.floating)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    return o


def zone(p):
    return next(lbl for thr, lbl in ZONES if p >= thr)


def tobit_fit(X, y, cens, start=None):
    k = X.shape[1]

    def nll(p):
        beta, s = p[:k], np.exp(p[k])
        mu = X @ beta
        ll = np.where(cens == 0, stats.norm.logpdf(np.nan_to_num(y), mu, s), stats.norm.logcdf((CUT - mu) / s))
        return -ll.sum()
    p0 = start if start is not None else np.r_[CUT, np.full(k - 1, 0.2), np.log(0.25)]
    r = optimize.minimize(nll, p0, method="BFGS")
    if not r.success:
        r = optimize.minimize(nll, r.x, method="Nelder-Mead", options={"maxiter": 40_000, "xatol": 1e-8, "fatol": 1e-10})
    return r.x[:k], float(np.exp(r.x[k])), r.x


def auc(score, t):
    r = stats.rankdata(score)
    n1, n0 = t.sum(), len(t) - t.sum()
    return float((r[t == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def history():
    h = pd.read_csv(HERE / "data" / "ssk_history.csv")
    h = h[h.suara.notna()].assign(ly=lambda d: np.log10(d.suara), rk=lambda d: d.peringkat.astype(int))
    rows = []
    for a, b in itertools.combinations(sorted(h.tahun.unique()), 2):
        for lim in (32, 24):
            A = h[(h.tahun == a) & (h.rk <= lim)].set_index("nama").ly
            Bv = h[(h.tahun == b) & (h.rk <= lim)].set_index("nama").ly
            com = A.index.intersection(Bv.index)
            if len(com) >= 5:
                rows.append({"t1": a, "t2": b, "jarak_tahun": b - a, "dibatasi_peringkat": lim,
                             "n_keduanya": len(com), "pearson_log_suara": round(float(np.corrcoef(A[com], Bv[com])[0, 1]), 3)})
    return pd.DataFrame(rows)


def pooled(hist, gap, lim):
    g = hist[(hist.jarak_tahun == gap) & (hist.dibatasi_peringkat == lim)]
    return float(np.average(g.pearson_log_suara, weights=g.n_keduanya)) if len(g) else np.nan


class Data:
    def __init__(self, d):
        self.d = d
        tr = d[d.ada_data_x_2024 == 1].reset_index(drop=True)
        self.tr = tr
        self.cens = tr.rank_2024.isna().to_numpy(int)
        self.y = np.where(self.cens == 0, np.log10(tr.suara_2024.fillna(1).to_numpy(float)), np.nan)
        mw = pd.read_csv(HERE / "data" / "mention2024_jendela.csv")
        self.W = sorted(mw.jendela.unique())
        self.m24 = {w: g.set_index("nama").log_akun_hari_pangkas for w, g in mw.groupby("jendela")}
        self.mx, self.sx, self.ztr = {}, {}, {}
        for f in X_FEATS:
            v = tr[f"x24_{f}"]
            self.mx[(f, None)], self.sx[(f, None)] = v.mean(), v.std(ddof=1)
            self.ztr[(f, None)] = ((v - v.mean()) / v.std(ddof=1)).to_numpy()
        for w in self.W:
            v = tr.nama.map(self.m24[w]).astype(float)
            assert v.notna().all(), "mention 2024 tidak lengkap"
            self.mx[(MEN, w)], self.sx[(MEN, w)] = v.mean(), v.std(ddof=1)
            self.ztr[(MEN, w)] = ((v - v.mean()) / v.std(ddof=1)).to_numpy()

    def anchors(self):
        """Member yang ada di kedua periode, tanpa yang sudah umumkan lulus (dipakai untuk penyetaraan & transisi).
        Member lulus dikeluarkan demi konsistensi dengan syarat "jika ikut": transisi diukur pada member yang lanjut."""
        d = self.d
        return d[(d.aktif_kini == 1) & (d.ada_data_x_2024 == 1) & (d.ada_data_x_kini == 1) & ~d.nama.isin(ANNOUNCED_GRAD)]

    @staticmethod
    def key(f, w):
        return (f, w if f == MEN else None)

    def x24(self, frame, f, w=None):
        return frame.nama.map(self.m24[w]).astype(float) if f == MEN else frame[f"x24_{f}"]

    @staticmethod
    def xnow(frame, f):
        return frame["mnow_log_akun_hari_pangkas"] if f == MEN else frame[f"xnow_{f}"]

    def design_train(self, spec, w=None):
        return np.column_stack([np.ones(len(self.tr))] + [self.ztr[self.key(f, w)] for f in SPECS[spec]])

    def pool(self, include_announced=False):
        d = self.d
        p = d[(d.aktif_kini == 1) & (d.ada_data_x_kini == 1)]
        if not include_announced:
            p = p[~p.nama.isin(ANNOUNCED_GRAD)]
        return p.reset_index(drop=True)

    def z24(self, frame, f, w=None):
        k = self.key(f, w)
        return ((self.x24(frame, f, w) - self.mx[k]) / self.sx[k]).to_numpy()

    def z_now(self, pool, f, stretch, w=None):
        k = self.key(f, w)
        anc = self.anchors()
        a24, anow = self.x24(anc, f, w), self.xnow(anc, f)
        m24, s24 = a24.mean(), a24.std(ddof=1)
        mnow, snow = anow.mean(), anow.std(ddof=1)
        eq = (self.xnow(pool, f) - mnow) * (s24 / snow if stretch else 1.0) + m24
        z = ((eq - self.mx[k]) / self.sx[k]).to_numpy()
        lo, hi = self.ztr[k].min(), self.ztr[k].max()
        return np.clip(z, lo, hi) if f == "log_post_per_bulan" else z

    def transition(self, f, stretch, w=None):
        """Regresi z_kini pada z_2024 di antara anchor: semua / mapan (gen ≤ 11) / gen-12 (pola generasi muda)."""
        d = self.d
        anc = self.anchors().reset_index(drop=True)
        z24 = self.z24(anc, f, w)
        zn = self.z_now(anc, f, stretch, w)
        gen = anc.generasi.to_numpy()
        out = {"kappa_all": float(np.corrcoef(z24, zn)[0, 1])}
        m = gen <= 11
        k, a = np.polyfit(z24[m], zn[m], 1)
        out.update(est_a=float(a), est_k=float(k), est_sd=float(np.std(zn[m] - (a + k * z24[m]), ddof=2)))
        g12 = gen == 12
        dz = zn[g12] - z24[g12]
        out.update(young_drift=float(dz.mean()), young_sd=float(dz.std(ddof=1)), n_gen12=int(g12.sum()))
        return out


def fit_spec(D, spec, rng):
    """Spesifikasi dengan mention dilatih per jendela 19 hari 2024 (13 jendela): metrik uji = rata-rata antar
    jendela; bootstrap memilih jendela acak tiap replikasi (noise satu jendela pendek ikut terbawa)."""
    wins = D.W if MEN in SPECS[spec] else [None]
    top = 1 - D.cens
    skor = np.where(D.cens == 0, D.y, CUT - 1)
    per, betas, loo_all, loop_all, raws = [], [], [], [], {}
    for w in wins:
        X = D.design_train(spec, w)
        beta, s, raw = tobit_fit(X, D.y, D.cens)
        raws[w] = raw
        betas.append(np.r_[beta, s])
        loo = np.empty(len(X))
        loo_p = np.empty(len(X))
        for i in range(len(X)):
            m = np.arange(len(X)) != i
            bi, si, _ = tobit_fit(X[m], D.y[m], D.cens[m], start=raw)
            loo[i] = X[i] @ bi
            loo_p[i] = stats.norm.sf((CUT - loo[i]) / si)
        pred = set(np.argsort(-loo)[:24])
        per.append({"auc": auc(loo, top), "benar": sum(top[i] for i in pred),
                    "rho": float(stats.spearmanr(loo, skor)[0]),
                    "rho24": float(stats.spearmanr(loo[top == 1], D.y[top == 1])[0]),
                    "brier": float(np.mean((loo_p - top) ** 2))})
        loo_all.append(loo)
        loop_all.append(loo_p)
    loo, loo_p = np.mean(loo_all, axis=0), np.mean(loop_all, axis=0)
    pred24 = set(np.argsort(-loo)[:24])
    boots = []
    while len(boots) < NBOOT:
        wi = int(rng.integers(len(wins)))
        w = wins[wi]
        X = D.design_train(spec, w)
        idx = rng.integers(0, len(X), len(X))
        if D.cens[idx].sum() < 5 or (1 - D.cens[idx]).sum() < 5:
            continue
        b, sb, _ = tobit_fit(X[idx], D.y[idx], D.cens[idx], start=raws[w])
        boots.append(np.r_[-1 if w is None else w, b, sb])
    bins = pd.cut(loo_p, [0, .1, .3, .7, .9, 1.0001], right=False)
    cal = (pd.DataFrame({"bin": bins, "p": loo_p, "masuk": top}).groupby("bin", observed=False)
           .agg(n=("p", "size"), rerata_peluang=("p", "mean"), benar_masuk=("masuk", "sum")).reset_index())
    cal["bin"] = cal["bin"].astype(str)
    pf = pd.DataFrame(per)
    bm = np.mean(betas, axis=0)
    res = {"spec": spec, "fitur": SPECS[spec], "jendela_mention": len(wins) if wins != [None] else 0,
           "beta": [round(float(v), 4) for v in bm[:-1]], "sigma": round(float(bm[-1]), 4),
           "loo_auc_masuk24": round(float(pf.auc.mean()), 3),
           "loo_auc_rentang_jendela": [round(float(pf.auc.min()), 3), round(float(pf.auc.max()), 3)],
           "loo_tebakan24_benar": round(float(pf.benar.mean()), 1),
           "loo_tebakan24_rentang_jendela": [int(pf.benar.min()), int(pf.benar.max())],
           "loo_spearman_semua": round(float(pf.rho.mean()), 3),
           "loo_spearman_dalam24": round(float(pf.rho24.mean()), 3),
           "loo_brier": round(float(pf.brier.mean()), 3),
           "kalibrasi_loo": cal.round(3).to_dict("records")}
    return {"boots": np.array(boots), "loo": loo, "loo_p": loo_p, "pred24": pred24, "summary": res, "wins": wins,
            "beta": bm[:-1], "sigma": float(bm[-1])}


def _gift_window(L, lo, hi):
    """Median gift per live setara IDN di satu jendela (Showroom dinormalkan dengan median platform di jendela itu)."""
    w = L[(L.mulai >= lo) & (L.mulai < hi)].copy()
    pm = w.groupby("platform").gift_idr.median()
    w["gift_setara_idn"] = w.gift_idr / w.platform.map(pm) * pm["IDN"]
    g = w.groupby("member").agg(n=("id", "size"), med=("gift_setara_idn", "median"),
                                porsi_sr=("platform", lambda s_: float((s_ == "SHOWROOM").mean())))
    bulan = max((min(hi, w.mulai.max()) - lo).days / 30.44, 1.0)
    g["per_bulan"] = g.n / bulan
    return g


def gift_features(d):
    """Fitur gift live: median gift per live (setara IDN) di jendela 2024 (latih) dan 2026 (ramal), plus status senior."""
    L = pd.read_csv(HERE / "data" / "recap_live_2024_2026.csv", encoding="utf-8-sig", dtype={"id": str})
    L["mulai"] = pd.to_datetime(L.mulai_wib)
    L = L.drop_duplicates("id")  # 28 baris id ganda (live sama tercatat dua kali)
    g24, gn = _gift_window(L, *GIFT24), _gift_window(L, *GIFTNOW)
    R = pd.read_csv(HERE / "data" / "rekap_live_gift_2026.csv", skipinitialspace=True)
    R.columns = [c.strip() for c in R.columns]
    gen = R.set_index("member").generasi.str.extract(r"(\d+)", expand=False).astype(float)
    d = d.copy()
    key = d.panggilan
    d["generasi"] = d.generasi.fillna(key.map(gen))  # 8 trainee gen-14 tanpa X tak punya generasi di fitur_member
    d["kohort_gift"] = np.select([d.generasi <= 9, d.generasi <= 11], [9, 10], d.generasi)  # gen 10–11 digabung
    lulus = d.nama.isin(ANNOUNCED_GRAD)
    # --- kini (2026 penuh): untuk meramal
    d["n_live_gift"] = key.map(gn.n)
    d["gift_median_per_live"] = key.map(gn.med)
    d["porsi_showroom_gift"] = key.map(gn.porsi_sr)
    ok = (d.n_live_gift >= GIFT_MIN_LIVE) & (d.aktif_kini == 1)
    d["log_gift"] = np.where(ok, np.log10(d.gift_median_per_live.fillna(0) + 1), np.nan)
    grp = d[ok & ~lulus].groupby("kohort_gift").log_gift
    mu, sd = grp.mean(), grp.std(ddof=1)
    rel = d.n_live_gift / (d.n_live_gift + GIFT_SHRINK_K)  # kepercayaan gift menurut jumlah live
    d["z_gift_kohort_mentah"] = (d.log_gift - d.kohort_gift.map(mu)) / d.kohort_gift.map(sd)
    d["z_gift_kohort"] = d.z_gift_kohort_mentah * rel
    d["gift_diimputasi"] = (~ok).astype(int)  # tanpa data gift cukup → rata-rata kohort (netral)
    d["log_gift_isi"] = (d.kohort_gift.map(mu) + rel * (d.log_gift - d.kohort_gift.map(mu))).fillna(d.kohort_gift.map(mu))
    d["z_gift_kohort_isi"] = d.z_gift_kohort.fillna(0.0)
    d["live_per_bulan"] = key.map(gn.per_bulan)
    lf = np.where(ok, np.log10(d.live_per_bulan.fillna(1)), np.nan)
    d["log_frek"] = lf
    gf = d[ok & ~lulus].groupby("kohort_gift").log_frek
    d["z_frek_kohort"] = ((d.log_frek - d.kohort_gift.map(gf.mean())) / d.kohort_gift.map(gf.std(ddof=1))).fillna(0.0)
    # --- 2024 (pra-voting): untuk melatih pada suara 2024 (fitur diukur SEBELUM hasil)
    d["n_live_gift24"] = key.map(g24.n)
    d["gift_median_per_live24"] = key.map(g24.med)
    ok24 = d.n_live_gift24 >= GIFT_MIN_LIVE
    rel24 = d.n_live_gift24 / (d.n_live_gift24 + GIFT_SHRINK_K)
    lg24 = np.log10(d.gift_median_per_live24.fillna(0) + 1)
    grp24 = d[ok24].assign(l=lg24).groupby("kohort_gift").l  # kohort 2024: ≤9, 10–11, 12 (gen 13+ belum ada)
    m24k = d.kohort_gift.map(grp24.mean())
    d["log_gift24"] = np.where(ok24, m24k + rel24 * (lg24 - m24k), np.nan)
    d["z_gift24_kohort"] = (lg24 - m24k) / d.kohort_gift.map(grp24.std(ddof=1)) * rel24
    d.loc[~ok24, "z_gift24_kohort"] = np.nan
    d["log_frek24"] = np.where(ok24, np.log10(key.map(g24.per_bulan).fillna(1)), np.nan)
    gf24 = d[ok24].groupby("kohort_gift").log_frek24
    d["z_frek24_kohort"] = ((d.log_frek24 - d.kohort_gift.map(gf24.mean())) / d.kohort_gift.map(gf24.std(ddof=1))).fillna(0.0)
    d["gift24_ada"] = ok24.astype(int)
    # penyetaraan skala gift mentah 2026 → 2024 lewat member yang punya data di kedua jendela (rata-rata & sebaran)
    a = ok & ok24 & ~lulus
    GIFT_INFO["anchor"] = (float(d.log_gift24[a].mean()), float(d.log_gift24[a].std(ddof=1)),
                              float(d.log_gift[a].mean()), float(d.log_gift[a].std(ddof=1)), int(a.sum()),
                              float(stats.spearmanr(d.log_gift24[a], d.log_gift[a])[0]))
    m24, s24, mn, sn = GIFT_INFO["anchor"][:4]
    d["log_gift_isi_skala24"] = (d.log_gift_isi - mn) / sn * s24 + m24
    d["senior"] = (d.generasi <= 9).astype(float)
    return d


def design_now(frame, spec, mx, sx, period="kini"):
    """period "2024": fitur gift pra-voting 2024 (latih & residu 2024); "kini": gift 2026 (ramal)."""
    cols = [np.ones(len(frame)), frame.senior.to_numpy(float)]
    if spec == "GK":
        v = frame.z_gift24_kohort if period == "2024" else frame.z_gift_kohort_isi
        cols.append(v.fillna(0.0).to_numpy(float))
    elif spec == "GR":
        v = frame.log_gift24 if period == "2024" else frame.log_gift_isi_skala24
        cols.append(((v.fillna(mx) if period == "2024" else v).to_numpy(float) - mx) / sx)
    if spec in GIFT_SPECS and GIFT_FREQ:  # frekuensi live, hanya generasi muda
        fz = frame.z_frek24_kohort if period == "2024" else frame.z_frek_kohort
        cols.append(fz.fillna(0.0).to_numpy(float) * (1 - frame.senior.to_numpy(float)))
    return np.column_stack(cols)


def fit_now(d, spec, rng):
    """Keluarga gift (versi 5): Tobit suara 2024 pada senior + gift PRA-VOTING 2024 (kandidat 2024 dengan ≥5 live)."""
    tr = d[(d.kandidat_2024 == 1) & (d.gift24_ada == 1)].reset_index(drop=True)
    cens = tr.rank_2024.isna().to_numpy(int)
    top = 1 - cens
    y = np.where(cens == 0, np.log10(tr.suara_2024.fillna(1).to_numpy(float)), np.nan)
    mx, sx = float(tr.log_gift24.mean()), float(tr.log_gift24.std(ddof=1))
    X = design_now(tr, spec, mx, sx, "2024")
    beta, s, raw = tobit_fit(X, y, cens)
    loo, loo_p = np.empty(len(X)), np.empty(len(X))
    for i in range(len(X)):
        m = np.arange(len(X)) != i
        bi, si, _ = tobit_fit(X[m], y[m], cens[m], start=raw)
        loo[i] = X[i] @ bi
        loo_p[i] = stats.norm.sf((CUT - loo[i]) / si)
    k24 = int(top.sum())
    pred = set(np.argsort(-loo)[:k24])
    skor = np.where(cens == 0, y, CUT - 1)
    boots = []
    while len(boots) < NBOOT:
        idx = rng.integers(0, len(X), len(X))
        if cens[idx].sum() < 5 or top[idx].sum() < 5:
            continue
        b, sb, _ = tobit_fit(X[idx], y[idx], cens[idx], start=raw)
        boots.append(np.r_[-1, b, sb])
    bins = pd.cut(loo_p, [0, .1, .3, .7, .9, 1.0001], right=False)
    cal = (pd.DataFrame({"bin": bins, "p": loo_p, "masuk": top}).groupby("bin", observed=False)
           .agg(n=("p", "size"), rerata_peluang=("p", "mean"), benar_masuk=("masuk", "sum")).reset_index())
    cal["bin"] = cal["bin"].astype(str)
    fitur = ["senior (gen ≤ 9)"] + ({"GK": ["z median gift per live 2024 dalam kohort"],
                                     "GR": ["z median gift per live 2024 (mentah)"]}.get(spec, []) + (["frekuensi live (gen ≥ 10)"] if spec in GIFT_SPECS and GIFT_FREQ else []))
    res = {"spec": spec, "fitur": fitur, "n_latih": len(tr), "masuk24_latih": k24,
           "beta": [round(float(v), 4) for v in beta], "sigma": round(s, 4),
           "loo_auc_masuk24": round(auc(X[:, 1], top) if spec == "GS" else auc(loo, top), 3),
           "loo_tebakan24_benar": (round(float(top[X[:, 1] == 1].sum() + (k24 - (X[:, 1] == 1).sum())
                                         * top[X[:, 1] == 0].mean()), 1) if spec == "GS" else int(sum(top[i] for i in pred))),
           "loo_tebakan_dari": k24, "loo_spearman_semua": round(float(stats.spearmanr(loo, skor)[0]), 3),
           "loo_spearman_dalam24": round(float(stats.spearmanr(loo[top == 1], y[top == 1])[0]), 3),
           "loo_brier": round(float(np.mean((loo_p - top) ** 2)), 3), "kalibrasi_loo": cal.round(3).to_dict("records"),
           "catatan": "fitur gift diukur Jan–Agu 2024, SEBELUM voting; hanya kandidat yang masih tercatat di data live (11 kandidat yang sudah keluar tidak ada)"
                      + ("; GS = prediktor biner: AUC dalam sampel dengan seri = 0,5, tebakan = harapan dengan pemecah seri acak"
                         if spec == "GS" else "")}
    return {"boots": np.array(boots), "loo": loo, "loo_p": loo_p, "pred24": pred, "summary": res, "wins": [None],
            "beta": beta, "sigma": s, "mx": mx, "sx": sx, "train": tr}


class Scenario:
    def __init__(self, D, fits, spec, stretch, kmode, pool):
        self.spec, self.stretch, self.kmode = spec, stretch, kmode
        self.name = f"{spec}|{'regang' if stretch else 'tanpa-regang'}|{'kappa-tunggal' if kmode == 'single' else 'kappa-per-generasi'}"
        self.fit = fits[spec]
        self.pool = pool
        self.feats = SPECS[spec]
        self.n = len(pool)
        # per jendela mention (None = tanpa mention): z 2024, z kini, transisi
        self.zc_raw, self.zc, self.zn, self.tr = {}, {}, {}, {}
        for w in self.fit["wins"]:
            self.zc_raw[w] = np.column_stack([D.z24(pool, f, w) for f in self.feats])
            self.zc[w] = np.nan_to_num(self.zc_raw[w])  # 0 hanya pengisi; member baru tidak memakai u_2024
            self.zn[w] = np.column_stack([D.z_now(pool, f, stretch, w) for f in self.feats])
            self.tr[w] = {f: D.transition(f, stretch, w) for f in self.feats}
        w0 = self.fit["wins"][0]
        self.zn_mean = np.mean([self.zn[w] for w in self.fit["wins"]], axis=0)  # untuk tampilan
        self.zc_raw_mean = np.mean([self.zc_raw[w] for w in self.fit["wins"]], axis=0)
        self.w0 = w0
        self.cont = (pool.ada_data_x_2024 == 1).to_numpy()
        self.ranked = pool.rank_2024.notna().to_numpy()
        self.y24 = np.log10(pool.suara_2024.fillna(1).to_numpy(float))
        self.young = (pool.generasi >= 13).to_numpy()
        hz = np.where(self.ranked, PART_RATE["berperingkat"], PART_RATE["lain"])
        self.p_ikut = (1 - hz) ** HORIZON
        self.noise = 1.0  # pengali derau ramalan (keluarga gift: dikalibrasi ke riwayat persistensi)

    def x_next(self, rng, w):
        out = np.empty_like(self.zn[w])
        for j, f in enumerate(self.feats):
            t, z = self.tr[w][f], self.zn[w][:, j]
            eta = rng.standard_normal(self.n)
            st = STEP_MEN if f == MEN else STEP
            if self.kmode == "single" or f == "log_post_per_bulan":
                k = max(t["kappa_all"], 0.0) ** st
                out[:, j] = k * z + np.sqrt(1 - k ** 2) * eta
            else:  # like & mention: mapan ikut regresi anchor gen ≤ 11, gen 13–14 ikut pola gen-12 (diskalakan)
                est = st * t["est_a"] + max(t["est_k"], 0.0) ** st * z + np.sqrt(st) * t["est_sd"] * eta
                yng = z + st * t["young_drift"] + np.sqrt(st) * t["young_sd"] * eta
                out[:, j] = np.where(self.young, yng, est)
        return out

    def run(self, rng, nsim, lam=None, lam_range=None, participation=True, persist=False, wins_only=None):
        n = self.n
        hit = np.zeros(n)
        ikut_n = np.zeros(n)
        ranks = np.empty((nsim, n), dtype=np.int16)
        pers = []
        boots = self.fit["boots"]
        if wins_only is not None:
            boots = boots[np.isin(boots[:, 0], list(wins_only))]
        k = len(self.feats) + 1
        for s in range(nsim):
            bb = boots[rng.integers(len(boots))]
            w = None if bb[0] < 0 else int(bb[0])
            beta, sb = bb[1:k + 1], bb[k + 1]
            lm = lam if lam is not None else rng.uniform(*lam_range)
            X24 = np.column_stack([np.ones(n), self.zc[w]])
            mu24 = X24 @ beta
            u = np.zeros(n)
            u[self.ranked] = self.y24[self.ranked] - mu24[self.ranked]
            unr = self.cont & ~self.ranked
            u[unr] = stats.truncnorm.rvs(-np.inf, (CUT - mu24[unr]) / sb, scale=sb, random_state=rng)
            Xn = np.column_stack([np.ones(n), self.x_next(rng, w)])
            sd = np.where(self.cont, np.sqrt(1 - lm ** 2) * sb, sb) * self.noise
            yn = Xn @ beta + np.where(self.cont, lm * u, 0.0) + sd * rng.standard_normal(n)
            ikut = rng.random(n) < self.p_ikut if participation else np.ones(n, bool)
            score = np.where(ikut, yn, -np.inf)
            order = np.argsort(-score)
            rk = np.empty(n, dtype=np.int16)
            rk[order] = np.arange(1, n + 1)
            ranks[s] = np.where(ikut, rk, 999)
            top = (rk <= 24) & ikut
            hit += top
            ikut_n += ikut
            if persist:
                m = self.ranked & top
                if m.sum() >= 5:
                    y24obs = self.y24[m]
                    pers.append(np.corrcoef(y24obs, yn[m])[0, 1])
        return {"p": hit / nsim, "p_ikut": hit / np.maximum(ikut_n, 1), "ranks": ranks,
                "persist": float(np.nanmean(pers)) if pers else np.nan}


class NowScenario(Scenario):
    """Keluarga gift (model kini): fitur yang sama dipakai untuk residu 2024 dan untuk SSK berikut; tanpa
    penyetaraan & transisi (σ latih sudah memuat perubahan ±2 tahun antara suara 2024 dan fitur 2026)."""

    def __init__(self, D, fits, spec, pool):
        self.spec, self.stretch, self.kmode = spec, None, None
        self.name = f"{spec}|kini"
        self.fit = fits[spec]
        self.pool = pool
        self.n = len(pool)
        self.feats = ["senior"] + ([] if spec == "GS" else ["gift"]) + (["frek"] if spec in GIFT_SPECS and GIFT_FREQ else [])
        Z = design_now(pool, spec, self.fit["mx"], self.fit["sx"])[:, 1:]  # gift 2026 → ramal
        Z24 = design_now(pool, spec, self.fit["mx"], self.fit["sx"], "2024")[:, 1:]  # gift 2024 → residu suara 2024
        self.zc_raw, self.zc, self.zn, self.tr = {None: Z24}, {None: Z24}, {None: Z}, {}
        self.zn_mean, self.zc_raw_mean = Z, Z24
        self.w0 = None
        self.cont = (pool.kandidat_2024 == 1).to_numpy()
        self.ranked = pool.rank_2024.notna().to_numpy()
        self.y24 = np.log10(pool.suara_2024.fillna(1).to_numpy(float))
        self.young = (pool.generasi >= 13).to_numpy()
        hz = np.where(self.ranked, PART_RATE["berperingkat"], PART_RATE["lain"])
        self.p_ikut = (1 - hz) ** HORIZON
        self.noise = NOISE_G.get("c", 1.0)

    def x_next(self, rng, w):
        return self.zn[None]


PART_RATE = {}
NOISE_G = {}  # pengali derau keluarga gift (diisi saat kalibrasi)
GIFT_INFO = {}


def main():
    rng = np.random.default_rng(SEED)
    rng_g = np.random.default_rng(SEED + 1)  # aliran acak terpisah untuk keluarga gift → hasil keluarga X = versi 3
    OUT.mkdir(exist_ok=True)
    d = gift_features(pd.read_csv(HERE / "fitur_member.csv"))
    D = Data(d)

    # laju keluar kandidat 2024 → kini (Des 2024 – Nov 2026 ≈ 1,92 tahun), dipisah berperingkat / tidak
    c24 = d[d.kandidat_2024 == 1]
    yrs = 1.92
    for lab, m in (("berperingkat", c24.rank_2024.notna()), ("lain", c24.rank_2024.isna())):
        g = c24[m]
        stay = ((g.aktif_kini == 1) & ~g.nama.isin(ANNOUNCED_GRAD)).mean()
        PART_RATE[lab] = float(1 - stay ** (1 / yrs))

    fits = {s: fit_spec(D, s, rng) for s in SPECS}
    bt = D.tr[["nama", "rank_2024", "suara_2024", "x24_med_like", "x24_n_post", "x24_post_per_bulan"]].copy()
    for s, f in fits.items():
        bt[f"prediksi_loo_{s}"] = np.round(f["loo"], 4)
        bt[f"peluang_loo_{s}"] = np.round(f["loo_p"], 3)
        bt[f"tebakan24_{s}"] = [int(i in f["pred24"]) for i in range(len(bt))]
    Xa = D.design_train("A")
    bt["selisih_log10_suara_vs_X"] = np.round(np.where(D.cens == 0, D.y - Xa @ fits["A"]["beta"], np.nan), 4)
    bt.to_csv(OUT / "backtest_2024.csv", index=False)
    gfits = {s: fit_now(d, s, rng_g) for s in (*GIFT_SPECS, "GS")}
    btg = gfits["GK"]["train"][["nama", "panggilan", "generasi", "rank_2024", "suara_2024", "n_live_gift24",
                                "z_gift24_kohort"]].copy()
    for s, f in gfits.items():
        btg[f"prediksi_loo_{s}"] = np.round(f["loo"], 4)
        btg[f"peluang_loo_{s}"] = np.round(f["loo_p"], 3)
        btg[f"tebakan_{s}"] = [int(i in f["pred24"]) for i in range(len(btg))]
    btg.to_csv(OUT / "backtest_2024_gift.csv", index=False)
    fits.update(gfits)
    trg = gfits["GK"]["train"]
    lab_g, ko_g, v_g = trg.rank_2024.notna().to_numpy(int), trg.kohort_gift.to_numpy(), trg.z_gift24_kohort.to_numpy(float)
    num_, den_ = 0.0, 0
    for k_ in np.unique(ko_g):
        pos, neg = v_g[(ko_g == k_) & (lab_g == 1)], v_g[(ko_g == k_) & (lab_g == 0)]
        num_ += (pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum()
        den_ += len(pos) * len(neg)
    ym = (trg.senior == 0).to_numpy() & (lab_g == 1)
    GIFT_DIAG = {"auc_dalam_generasi_latih": round(num_ / den_, 3), "pasangan_dalam_generasi": int(den_),
                 "spearman_gift_vs_suara_muda_masuk24": round(float(stats.spearmanr(v_g[ym], np.log10(trg.suara_2024.to_numpy(float)[ym]))[0]), 3),
                 "n_muda_masuk24": int(ym.sum())}

    hist = history()
    hist.to_csv(OUT / "riwayat_persistensi.csv", index=False)
    target = {g: pooled(hist, g, 24) for g in (1, 2, 3)}

    pool = D.pool()

    def calibrate(spec, now=False):
        """λ per keluarga spesifikasi: korelasi log suara 2024 vs berikut (member masuk 24 besar dua kali) = riwayat."""
        b = NowScenario(D, fits, spec, pool) if now else Scenario(D, fits, spec, True, "single", pool)
        r_ = rng_g if now else rng
        rows = []
        for lm in np.round(np.arange(0, 0.95, 0.1), 1):
            r = b.run(r_, NCAL, lam=lm, participation=False, persist=True)
            rows.append({"keluarga": spec, "lambda": lm, "korelasi_simulasi": round(r["persist"], 3)})
        c = pd.DataFrame(rows)
        tgt = target[GAP_YEARS]
        ok = c[(c.korelasi_simulasi - tgt).abs() <= 0.07]["lambda"].to_numpy()
        if len(ok) == 0:
            ok = c.iloc[[(c.korelasi_simulasi - tgt).abs().idxmin()]]["lambda"].to_numpy()
        return c, (float(max(0.0, ok.min() - 0.05)), float(min(0.95, ok.max() + 0.05)))

    cal_old, lam_old = calibrate("A")
    cal_new, lam_new = calibrate("AM")
    cal_gift, lam_gift = calibrate("GK", now=True)
    tgt = target[GAP_YEARS]
    r0 = float(cal_gift.loc[cal_gift["lambda"] == 0.0, "korelasi_simulasi"].iloc[0])
    kal_gift = {"metode": "lambda", "target": round(tgt, 3), "korelasi_lambda0": r0,
                "lambda_dalam_toleransi": bool(((cal_gift.korelasi_simulasi - tgt).abs() <= TOL).any())}
    if r0 > tgt:  # bahkan tanpa membawa residu 2024 (λ = 0) keluarga gift lebih persisten dari riwayat → besarkan derau
        #           sampai korelasi = target (keluarga X dikalibrasi ke sekitar target lewat λ; ini padanannya)
        b = NowScenario(D, fits, "GK", pool)
        rows = []
        for c in np.round(np.arange(1.0, 2.01, 0.05), 2):
            b.noise = c
            r = b.run(rng_g, NCAL, lam=0.0, participation=False, persist=True)
            rows.append({"keluarga": "GK", "lambda": 0.0, "pengali_derau": c, "korelasi_simulasi": round(r["persist"], 3)})
        cn = pd.DataFrame(rows)
        c_star = float(cn.loc[(cn.korelasi_simulasi - tgt).abs().idxmin(), "pengali_derau"])
        NOISE_G["c"] = c_star
        lam_gift = (0.0, 0.0)
        kal_gift.update(metode="pengali derau pada λ = 0", pengali_derau=c_star,
                        korelasi_pada_c=float(cn.loc[cn.pengali_derau == c_star, "korelasi_simulasi"].iloc[0]))
        cal_gift = pd.concat([cal_gift, cn])
    cal = pd.concat([cal_old, cal_new, cal_gift])
    cal.to_csv(OUT / "kalibrasi_lambda.csv", index=False)
    lam_of = {sp: (lam_new if sp in MAIN else lam_old) for sp in SPECS}
    lam_of.update({sp: lam_gift for sp in (*GIFT_SPECS, "GS")})

    # 16 skenario X: 8 tanpa mention (A/B) + 8 dengan mention (AM/BM), masing-masing dengan λ keluarganya
    scen = [Scenario(D, fits, sp, st, km, pool) for sp in OLD + MAIN for st in (True, False) for km in ("single", "group")]
    runs = {sc.name: sc.run(rng, NSIM, lam_range=lam_of[sc.spec]) for sc in scen}
    # + 2 skenario keluarga gift (senior + gift; kohort / mentah)
    scen_g = [NowScenario(D, fits, sp, pool) for sp in GIFT_SPECS]
    runs_g = {sc.name: sc.run(rng_g, NSIM_G, lam_range=lam_gift) for sc in scen_g}
    base = scen[len(scen) // 2]  # AM|regang|kappa-tunggal (untuk tampilan z)
    assert base.spec == "AM" and base.stretch and base.kmode == "single"
    fam = {"tanpa_mention": [sc.name for sc in scen if sc.spec in OLD],
           "dengan_mention": [sc.name for sc in scen if sc.spec in MAIN], "gift": list(runs_g)}
    runs = {**runs, **runs_g}
    names = list(runs)

    def fam_mean(M):
        """Rata-rata per keluarga (kolom M berurutan seperti `names`)."""
        return {f: M[:, [names.index(n) for n in ns]].mean(1) for f, ns in fam.items()}

    P_ik = np.column_stack([r["p_ikut"] for r in runs.values()])
    P = np.column_stack([r["p"] for r in runs.values()])
    F_ik, F = fam_mean(P_ik), fam_mean(P)
    P_old, P_new, P_gift = F_ik["tanpa_mention"], F_ik["dengan_mention"], F_ik["gift"]
    def blend(Fm, w=W_GIFT):
        return (1 - w) / 2 * (Fm["tanpa_mention"] + Fm["dengan_mention"]) + w * Fm["gift"]
    P_main, P_main_u = blend(F_ik), blend(F)
    P_x = (P_old + P_new) / 2  # = hasil utama versi 3 (tanpa keluarga gift)
    P_w13 = blend(F_ik, W_GIFT_ALT[1])
    ranks = np.vstack([r["ranks"] for r in runs.values()])  # 128.000 simulasi X + 42.666 gift (tumpukan peringkat; bobot di sini ≈ 3/8, 3/8, 1/4)

    def lam_run(**kw):
        out = {sc.name: sc.run(rng, NLAM, **kw)["p_ikut"] for sc in scen}
        out.update({sc.name: sc.run(rng_g, NLAM * 4, **kw)["p_ikut"] for sc in scen_g})
        return blend(fam_mean(np.column_stack([out[n] for n in names])))
    lam0 = lam_run(lam=0.0)
    lam8 = lam_run(lam=0.8)
    lam_lo = lam_run(lam_range=(0.1, 0.3))
    # dekomposisi keluarga gift: senior saja (tanpa gift)
    P_sen = NowScenario(D, fits, "GS", pool).run(rng_g, NSIM, lam_range=lam_gift)["p_ikut"]
    # sensitivitas: jendela mention 2024 mana yang jadi patokan (awal setelah pengumuman vs paling dekat voting)
    sub = {}
    for lab, ws in (("awal", {0, 1, 2}), ("akhir", {10, 11, 12})):
        sub[lab] = np.mean([sc.run(rng, NSIM_SUB, lam_range=lam_new, wins_only=ws)["p_ikut"]
                            for sc in scen if sc.spec in MAIN], axis=0)
    # di luar jangkauan 2024: jarak Mahalanobis (z like, z mention) terhadap 43 kandidat 2024
    Z24 = np.column_stack([D.ztr[("log_med_like", None)], np.mean([D.ztr[(MEN, w)] for w in D.W], axis=0)])
    Ci = np.linalg.inv(np.cov(Z24.T))
    md = lambda Z: np.sqrt(np.einsum("ij,jk,ik->i", Z - Z24.mean(0), Ci, Z - Z24.mean(0)))  # noqa: E731
    md_max24 = float(md(Z24).max())
    md_now = md(base.zn_mean[:, :2])

    res = pool[["nama", "panggilan", "generasi", "tim", "rank_2024", "suara_2024", "x24_med_like", "xnow_med_like",
                "xnow_post_per_bulan", "xnow_n_post", "hiatus_dibuang", "mnow_akun_hari_pangkas",
                "mnow_porsi_hari_puncak"]].copy()
    res["z_like_2024"] = np.round(base.zc_raw_mean[:, 0], 3)
    res["z_like_kini"] = np.round(base.zn_mean[:, 0], 3)
    res["z_mention_2024"] = np.round(base.zc_raw_mean[:, 1], 3)
    res["z_mention_kini"] = np.round(base.zn_mean[:, 1], 3)
    if X_SPREAD:
        js = base.feats.index(SPREAD)
        res["z_sebaran_like_2024"] = np.round(base.zc_raw_mean[:, js], 3)
        res["z_sebaran_like_kini"] = np.round(base.zn_mean[:, js], 3)
    res["n_live_jendela_gift"] = pool.n_live_gift.to_numpy()
    res["gift_median_per_live"] = pool.gift_median_per_live.to_numpy()
    res["z_gift_dalam_kohort"] = np.round(pool.z_gift_kohort.to_numpy(float), 3)
    res["z_gift_2024_dalam_kohort"] = np.round(pool.z_gift24_kohort.to_numpy(float), 3)
    res["gift_diimputasi"] = np.where(pool.gift_diimputasi == 1, "ya", "")
    res["peluang_24_jika_ikut"] = np.round(P_main, 3)
    res["peluang_24_min"] = np.round(P_ik.min(1), 3)
    res["peluang_24_maks"] = np.round(P_ik.max(1), 3)
    res["peluang_24_tanpa_syarat"] = np.round(P_main_u, 3)
    res["peluang_24_tanpa_mention"] = np.round(P_old, 3)
    res["peluang_24_dengan_mention"] = np.round(P_new, 3)
    res["peluang_24_keluarga_gift"] = np.round(P_gift, 3)
    res["peluang_24_tanpa_gift"] = np.round(P_x, 3)
    res["peluang_24_senior_saja"] = np.round(P_sen, 3)
    res["selisih_karena_mention"] = np.round(P_new - P_old, 3)
    res["selisih_gift_vs_X"] = np.round(P_gift - P_x, 3)
    res["pergeseran_karena_gift"] = np.round(P_main - P_x, 3)
    res["zona_tanpa_mention"] = [zone(p) for p in P_old]
    res["zona_dengan_mention"] = [zone(p) for p in P_new]
    res["zona_keluarga_gift"] = [zone(p) for p in P_gift]
    res["zona_tanpa_gift"] = [zone(p) for p in P_x]
    res["zona_tegas"] = np.where((res.zona_tanpa_mention == res.zona_dengan_mention)
                                 & (res.zona_tanpa_mention == res.zona_keluarga_gift), "ya", "")
    res["zona_tegas_tanpa_gift"] = np.where(res.zona_tanpa_mention == res.zona_dengan_mention, "ya", "")
    res["peluang_24_bobot_gift_1per3"] = np.round(P_w13, 3)
    res["zona_stabil_bobot_gift"] = np.where([zone(a) == zone(b) == zone(c) for a, b, c in zip(P_x, P_main, P_w13)], "ya", "")
    thr = np.array([0.1, 0.3, 0.7, 0.9])
    res["dekat_batas_zona"] = np.where(np.abs(P_main[:, None] - thr[None, :]).min(1) < 0.03, "ya", "")
    res["porsi_showroom_gift"] = np.round(pool.porsi_showroom_gift.to_numpy(float), 2)
    res["peluang_mention_patokan_awal_2024"] = np.round(sub["awal"], 3)
    res["peluang_mention_patokan_akhir_2024"] = np.round(sub["akhir"], 3)
    res["jarak_dari_pola_2024"] = np.round(md_now, 2)
    res["di_luar_jangkauan_2024"] = np.where(md_now > md_max24, "ya", "")
    res["peluang_ikut"] = np.round(base.p_ikut, 3)
    res["peluang_bila_lambda_0"] = np.round(lam0, 3)
    res["peluang_bila_lambda_0.8"] = np.round(lam8, 3)
    res["peluang_bila_lambda_0.1-0.3"] = np.round(lam_lo, 3)
    res["selisih_lambda"] = np.round(lam8 - lam0, 3)
    res["kandidat_2024"] = pool.kandidat_2024.to_numpy()
    res["bergantung_dompet_2024"] = np.where(np.abs(lam8 - lam0) > 0.2, "ya", "")
    for j, nm in enumerate(runs):
        res[f"skenario_{nm}"] = np.round(P_ik[:, j], 3)
    rk = np.where(ranks == 999, np.nan, ranks.astype(float))
    res["peringkat_median"] = np.nanmedian(rk, axis=0)
    res["peringkat_p10"] = np.nanpercentile(rk, 10, axis=0)
    res["peringkat_p90"] = np.nanpercentile(rk, 90, axis=0)
    res["zona"] = [zone(p) for p in res.peluang_24_jika_ikut]
    res["stabil_di_atas_50%"] = np.where(res.peluang_24_min >= 0.5, "ya", "")
    res = res.sort_values(["peluang_24_jika_ikut", "peringkat_median"], ascending=[False, True])
    res.insert(0, "urut", range(1, len(res) + 1))
    res.to_csv(OUT / "prediksi_zona24.csv", index=False)

    # member yang mengumumkan lulus: peluang hipotetis bila HANYA dia tetap ikut (member lulus lain tetap tidak dihitung),
    # dengan metode tabel utama: 16 skenario X + 2 gift, keikutsertaan pesaing diacak → sebanding dengan peluang_24_jika_ikut.
    # (Versi ≤ 4: skenario dasar saja, semua pesaing pasti ikut, semua member lulus ditambahkan sekaligus → angka lebih rendah.)
    rng_h = np.random.default_rng(SEED + 2)  # aliran acak sendiri → tidak mengganggu hasil utama
    pool_all = D.pool(include_announced=True)
    grad = pool_all[pool_all.nama.isin(ANNOUNCED_GRAD)][["nama", "panggilan", "generasi", "rank_2024"]].copy()
    hyp_p, hyp_lo, hyp_hi = [], [], []
    for nm in grad.nama:
        pl = pool_all[~pool_all.nama.isin(set(ANNOUNCED_GRAD) - {nm})].reset_index(drop=True)
        j = int(np.flatnonzero(pl.nama.to_numpy() == nm)[0])
        out_h = {}
        for sc in [Scenario(D, fits, sp, st, km, pl) for sp in OLD + MAIN for st in (True, False) for km in ("single", "group")]:
            out_h[sc.name] = sc.run(rng_h, NSIM_SUB, lam_range=lam_of[sc.spec])["p_ikut"][j]
        for sc in [NowScenario(D, fits, sp, pl) for sp in GIFT_SPECS]:
            out_h[sc.name] = sc.run(rng_h, NSIM_SUB * 2, lam_range=lam_gift)["p_ikut"][j]
        v = np.array([out_h[n] for n in names])
        hyp_p.append(float(blend({f: v[[names.index(n) for n in ns]].mean() for f, ns in fam.items()})))
        hyp_lo.append(float(v.min()))
        hyp_hi.append(float(v.max()))
    grad["peluang_24_bila_tetap_ikut"] = np.round(hyp_p, 3)
    grad["peluang_24_min"] = np.round(hyp_lo, 3)
    grad["peluang_24_maks"] = np.round(hyp_hi, 3)
    grad["catatan"] = grad.nama.map(ANNOUNCED_GRAD)
    grad["metode"] = ("hanya member ini ditambahkan kembali (member lulus lain tetap tidak dihitung); 16 skenario X + 2 gift "
                      "seperti tabel utama, keikutsertaan pesaing diacak → sebanding dengan peluang_24_jika_ikut")
    grad.to_csv(OUT / "umumkan_lulus.csv", index=False)

    # 8 trainee gen-14 tanpa akun X: hanya keluarga gift yang bisa menilai mereka (tak butuh data X)
    nox_mask = (d.aktif_kini == 1) & (d.ada_data_x_kini == 0) & ~d.nama.isin(ANNOUNCED_GRAD)
    pool_aux = pd.concat([pool, d[nox_mask]], ignore_index=True)
    aux = np.mean([NowScenario(D, fits, sp, pool_aux).run(rng_g, NSIM, lam_range=lam_gift)["p_ikut"] for sp in GIFT_SPECS], axis=0)
    nox = pool_aux.iloc[len(pool):][["nama", "panggilan", "generasi", "n_live_gift", "gift_median_per_live", "z_gift_kohort"]].copy()
    nox["peluang_24_keluarga_gift_jika_ikut"] = np.round(aux[len(pool):], 3)
    nox["keterangan"] = "trainee tanpa akun X resmi — hanya dinilai keluarga gift (senior + gift); bukan bagian tabel utama"
    nox.sort_values("peluang_24_keluarga_gift_jika_ikut", ascending=False).to_csv(OUT / "tanpa_data_x.csv", index=False)
    geser_aux = aux[:len(pool)] - P_gift  # dampak bila 8 trainee ikut dihitung, pada keluarga gift

    top24 = res.nlargest(24, "peluang_24_tanpa_syarat")
    fam_of = {n: f for f, ns in fam.items() for n in ns}
    sc_tab = pd.DataFrame([{"skenario": nm, "keluarga": fam_of[nm], "jumlah_peluang": round(float(r["p"].sum()), 2),
                            "zona_beda_dari_rata2": int(sum(zone(a) != zone(b) for a, b in zip(r["p_ikut"], P_main)))}
                           for nm, r in runs.items()])
    sc_tab.to_csv(OUT / "skenario.csv", index=False)
    g13 = (pool.generasi == 13).to_numpy()
    summary = {
        "versi": "5.1 (gift 2024→2026 + koreksi gift dari sedikit live; sebaran like hanya pembanding; 30 Nov 2026)",
        "backtest_2024": {s: f["summary"] for s, f in fits.items()},
        "catatan_backtest": "X diukur di siklus yang sama dengan suara 2024 → kemungkinan terlalu optimistis, bukan uji ramalan. Spesifikasi M: rata-rata 13 jendela mention 19 hari. Keluarga gift (GK/GR/GS): fitur diukur 2026, SESUDAH hasil 2024, di 37 kandidat yang masih aktif → batas atas.",
        "lambda_rentang_gift": [round(v, 2) for v in lam_gift],
        "kalibrasi_gift": kal_gift,
        "diagnostik_gift": GIFT_DIAG,
        "gift_data": {"sumber": "recap_live_2024_2026.csv (per live, Jan 2024 – Nov 2026)",
                      "jendela_latih_2024": "1 Jan – 31 Agu 2024 (pra-voting)", "jendela_ramal": "1 Jan – akhir data 2026",
                      "anchor_n": GIFT_INFO["anchor"][4], "spearman_gift_2024_vs_2026_anchor": round(GIFT_INFO["anchor"][5], 3)},
        "bobot_keluarga": {"tanpa_mention": (1 - W_GIFT) / 2, "dengan_mention": (1 - W_GIFT) / 2, "gift": W_GIFT,
                           "catatan": "bobot gift = penilaian (bukti lebih tipis); kepekaan: kolom peluang_24_tanpa_gift (0) dan peluang_24_bobot_gift_1per3"},
        "zona_stabil_bobot_gift_0_sd_1per3": int((res.zona_stabil_bobot_gift == "ya").sum()),
        "dekat_batas_zona": res.loc[res.dekat_batas_zona == "ya", "panggilan"].tolist(),
        "zona_hitung_bobot_1per3": pd.Series([zone(p) for p in P_w13]).value_counts().reindex([z for _, z in ZONES], fill_value=0).to_dict(),
        "kursi_gen13_keluarga_gift_jika_ikut": round(float(P_gift[g13].sum()), 2),
        "kursi_gen13_tanpa_gift_jika_ikut": round(float(P_x[g13].sum()), 2),
        "kursi_gen13_jika_ikut": round(float(P_main[g13].sum()), 2),
        "kursi_gen13_senior_saja_jika_ikut": round(float(P_sen[g13].sum()), 2),
        "kursi_senior_gen_le9": {"tanpa_gift": round(float(P_x[(pool.generasi <= 9).to_numpy()].sum()), 2),
                                 "keluarga_gift": round(float(P_gift[(pool.generasi <= 9).to_numpy()].sum()), 2),
                                 "utama": round(float(P_main[(pool.generasi <= 9).to_numpy()].sum()), 2),
                                 "jumlah_member": int((pool.generasi <= 9).sum())},
        "zona_berubah_karena_gift": int(sum(zone(a) != zone(b) for a, b in zip(P_main, P_x))),
        "bergeser_ge_10_poin_karena_gift": res.loc[res.pergeseran_karena_gift.abs() >= 0.10, "panggilan"].tolist(),
        "zona_tegas_tiga_keluarga": int((res.zona_tegas == "ya").sum()),
        "zona_tegas_tanpa_gift": int((res.zona_tegas_tanpa_gift == "ya").sum()),
        "gift_diimputasi_di_tabel": res.loc[res.gift_diimputasi == "ya", "panggilan"].tolist(),
        "tanpa_data_x_keluarga_gift": nox[["panggilan", "peluang_24_keluarga_gift_jika_ikut"]].to_dict("records"),
        "tanpa_data_x_kursi_keluarga_gift": round(float(aux[len(pool):].sum()), 2),
        "tanpa_data_x_pergeseran_maks_member_lain": round(float(np.abs(geser_aux).max()), 3),
        "riwayat_korelasi_top24_per_jarak": {str(g): round(v, 3) for g, v in target.items()},
        "jarak_tahun_diasumsikan": GAP_YEARS, "kalibrasi_lambda": cal.to_dict("records"),
        "lambda_rentang_tanpa_mention": [round(v, 2) for v in lam_old],
        "lambda_rentang_dengan_mention": [round(v, 2) for v in lam_new],
        "transisi_x": {f: {k: round(v, 3) for k, v in D.transition(f, True).items()} for f in SPECS["B"]},
        "kappa_mention_rerata_jendela": round(float(np.mean([D.transition(MEN, True, w)["kappa_all"] for w in D.W])), 3),
        "jendela_mention_kini": "26 Okt – 13 Nov 2026 (19 hari)",
        "laju_keluar_per_tahun": {k: round(v, 3) for k, v in PART_RATE.items()}, "cakrawala_tahun": HORIZON,
        "umumkan_lulus_tidak_dihitung": grad[["panggilan", "rank_2024", "peluang_24_bila_tetap_ikut"]].to_dict("records"),
        "jumlah_dimodelkan": len(pool), "tidak_dimodelkan_tanpa_akun_x": d[nox_mask].nama.tolist(),
        "jumlah_anchor_penyetaraan": int(len(D.anchors())),
        "jumlah_anchor_gen12": int((D.anchors().generasi == 12).sum()),
        "zona_hitung": res.zona.value_counts().reindex([z for _, z in ZONES], fill_value=0).to_dict(),
        "kelompok_deck_4": {"≥90%": int((res.peluang_24_jika_ikut >= 0.9).sum()),
                            "70–90%": int(((res.peluang_24_jika_ikut >= 0.7) & (res.peluang_24_jika_ikut < 0.9)).sum()),
                            "30–70%": int(((res.peluang_24_jika_ikut >= 0.3) & (res.peluang_24_jika_ikut < 0.7)).sum()),
                            "<30%": int((res.peluang_24_jika_ikut < 0.3).sum())},
        "stabil_di_atas_50%_semua_skenario": int((res.peluang_24_min >= 0.5).sum()),
        "perkiraan_tebakan_benar_dari_24": round(float(top24.peluang_24_tanpa_syarat.sum()), 1),
        "jumlah_peluang_tanpa_syarat": round(float(res.peluang_24_tanpa_syarat.sum()), 2),
        "kursi_gen13_tanpa_syarat": round(float(res[res.generasi == 13].peluang_24_tanpa_syarat.sum()), 2),
        "kursi_gen13_jika_spec_AM": round(float(np.mean([runs[k]["p"] for k in runs if k.startswith("AM|")], axis=0)[(pool.generasi == 13).to_numpy()].sum()), 2),
        "kursi_gen13_jika_spec_BM": round(float(np.mean([runs[k]["p"] for k in runs if k.startswith("BM|")], axis=0)[(pool.generasi == 13).to_numpy()].sum()), 2),
        "kursi_gen13_tanpa_mention_jika_ikut": round(float(P_old[(pool.generasi == 13).to_numpy()].sum()), 2),
        "kursi_gen13_dengan_mention_jika_ikut": round(float(P_new[(pool.generasi == 13).to_numpy()].sum()), 2),
        "zona_berubah_karena_mention": int((res.zona_tanpa_mention != res.zona_dengan_mention).sum()),
        "bergeser_ge_10_poin_karena_mention": res.loc[res.selisih_karena_mention.abs() >= 0.10, "panggilan"].tolist(),
        "zona_berubah_patokan_awal": int(sum(zone(a) != zone(b) for a, b in zip(sub["awal"], P_old))),
        "zona_berubah_patokan_akhir": int(sum(zone(a) != zone(b) for a, b in zip(sub["akhir"], P_old))),
        "di_luar_jangkauan_2024": res.loc[res.di_luar_jangkauan_2024 == "ya", "panggilan"].tolist(),
        "jarak_mahalanobis_maks_2024": round(md_max24, 2),
        "jumlah_peluang_member_ge70": round(float(res[res.peluang_24_jika_ikut >= 0.7].peluang_24_jika_ikut.sum()), 2),
        "jumlah_member_ge70": int((res.peluang_24_jika_ikut >= 0.7).sum()),
        "jumlah_peluang_member_stabil": round(float(res[res.peluang_24_min >= 0.5].peluang_24_jika_ikut.sum()), 2),
        "zona_berubah_bila_lambda_0.1-0.3": int(sum(zone(a) != zone(b) for a, b in zip(lam_lo, res.peluang_24_jika_ikut.reindex(range(len(lam_lo))).fillna(0)))),
        "skenario": sc_tab.to_dict("records"), "seed": SEED, "nsim_per_skenario": NSIM, "nsim_per_skenario_gift": NSIM_G}
    (OUT / "ringkasan.json").write_text(json.dumps(_nan_none(summary), ensure_ascii=False, indent=1, default=str, allow_nan=False),
                                     encoding="utf-8")
    bt_short = {s: {k: v for k, v in f["summary"].items() if k in ("beta", "sigma", "loo_auc_masuk24", "loo_tebakan24_benar",
                                                                    "loo_tebakan_dari", "loo_brier", "n_latih")}
                for s, f in fits.items()}
    print(json.dumps(bt_short, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k not in ("skenario", "backtest_2024", "kalibrasi_lambda")},
                     ensure_ascii=False, indent=1, default=str)[:7000])
    print(sc_tab.to_string(index=False))
    print(res[["urut", "panggilan", "generasi", "rank_2024", "z_gift_dalam_kohort", "peluang_24_jika_ikut", "peluang_24_min",
               "peluang_24_maks", "peluang_24_tanpa_gift", "peluang_24_keluarga_gift", "peluang_24_senior_saja",
               "pergeseran_karena_gift", "zona", "zona_tegas"]].to_string(index=False))
    print(grad.to_string(index=False))
    print(nox.to_string(index=False))


if __name__ == "__main__":
    main()
