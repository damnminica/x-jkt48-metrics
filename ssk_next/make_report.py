"""Excel + grafik untuk model zona 24 besar SSK berikutnya (versi 5.1: keluarga gift dilatih gift 2024, diramal dari gift 2026 penuh; Lily tidak dihitung; sebaran like hanya pembanding dari hasil_v52/).

Pakai: uv run --python 3.12 --with numpy==2.1.3 --with pandas==2.2.3 --with openpyxl==3.1.5 --with matplotlib==3.9.2 \
       python ssk_next/make_report.py
Masukan: ssk_next/hasil/*.csv + ringkasan.json (model_zona24.py), ssk_next/fitur_member.csv
Keluaran: exports/JKT48_SSK_berikutnya_zona24.xlsx, ssk_next/report/fig_zona24_peluang.png
Palet grafik = palet referensi dataviz (biru/oranye, lolos validator).
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from openpyxl import Workbook  # noqa: E402
from openpyxl.styles import Alignment, Font, PatternFill  # noqa: E402
from openpyxl.utils import get_column_letter  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RES = HERE / "hasil"
REP = HERE / "report"
XLSX = ROOT / "exports" / "JKT48_SSK_berikutnya_zona24.xlsx"
SURFACE, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8984", "#e6e5e1"
BLUE, ORANGE = "#2a78d6", "#eb6834"
HEAD = PatternFill("solid", fgColor="1F3864")
ZONE_FILL = {"Sangat mungkin": "D9EAD3", "Cenderung masuk": "E2EFDA", "Persaingan ketat": "FFF2CC",
             "Perlu lonjakan": "FCE4D6", "Berat": "F2F2F2"}


def id_(v):
    """Angka desimal gaya Indonesia (koma)."""
    return str(v).replace(".", ",")


def note(r):
    out = []
    if isinstance(r.hiatus_dibuang, str) and r.hiatus_dibuang:
        out.append(f"hiatus {r.hiatus_dibuang}")
    if r.kandidat_2024 == 0:
        out.append("belum ikut SSK 2024 — hanya data kini (X + gift)")
    elif pd.isna(r.rank_2024):
        out.append("ikut 2024, di luar 24 besar")
    if r.bergantung_dompet_2024 == "ya":
        arah = "terangkat" if r.selisih_lambda > 0 else "tertahan"
        out.append(f"bergantung asumsi λ: {arah} oleh suara 2024 di luar X")
    if r.generasi == 13 and r.xnow_post_per_bulan > 173:
        out.append("frekuensi post di atas maksimum 2024 (dipotong)")
    if r.xnow_n_post < 300 and r.generasi == 14:
        out.append("data X pendek (baru debut)")
    if r.gift_diimputasi == "ya":
        out.append("live di jendela gift < 5 → gift diisi rata-rata generasinya (netral)")
    if abs(r.pergeseran_karena_gift) >= 0.10:
        out.append(f"bergeser {r.pergeseran_karena_gift * 100:+.0f} poin karena keluarga gift")
    if r.dekat_batas_zona == "ya":
        out.append("di tepi zona (±3 poin dari batas)")
    if isinstance(r.porsi_showroom_gift, float) and r.porsi_showroom_gift >= 0.5:
        out.append(f"gift sebagian besar dari Showroom ({r.porsi_showroom_gift:.0%} live) — disetarakan ke IDN")
    return "; ".join(out)


def sheet(wb, title, df, widths=None, pct=(), zone_col=None, wrap=(), freeze="C2"):
    ws = wb.create_sheet(title)
    ws.append(list(df.columns))
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for row in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and np.isnan(v)) else v for v in row])
    cols = list(df.columns)
    for name in pct:
        j = cols.index(name) + 1
        for r in range(2, ws.max_row + 1):
            ws.cell(r, j).number_format = "0%"
    if zone_col:
        j = cols.index(zone_col) + 1
        for r in range(2, ws.max_row + 1):
            z = ws.cell(r, j).value
            if z in ZONE_FILL:
                for c in ws[r]:
                    c.fill = PatternFill("solid", fgColor=ZONE_FILL[z])
    for name in wrap:
        j = cols.index(name) + 1
        for r in range(2, ws.max_row + 1):
            ws.cell(r, j).alignment = Alignment(wrap_text=True, vertical="top")
    for j, col in enumerate(cols, 1):
        ws.column_dimensions[get_column_letter(j)].width = (widths or {}).get(col, max(10, min(26, len(col) + 2)))
    ws.freeze_panes = freeze
    ws.auto_filter.ref = ws.dimensions
    return ws


def chart(pred):
    p = pred.reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(8.6, 0.215 * len(p) + 1.9))
    y = np.arange(len(p))[::-1]
    for thr in (0.1, 0.3, 0.7, 0.9):
        ax.axvline(thr, color=MUTED, lw=0.9, ls=(0, (3, 3)), zorder=0)
    labels = [(0.05, "berat"), (0.2, "perlu\nlonjakan"), (0.5, "persaingan ketat"), (0.8, "cenderung\nmasuk"), (0.955, "sangat\nmungkin")]
    for xv, t in labels:
        ax.text(xv, len(p) + 0.2, t, ha="center", va="bottom", fontsize=7.4, color=INK2)
    for yi, r in zip(y, p.itertuples()):
        col = BLUE if not pd.isna(r.rank_2024) else ORANGE
        ax.plot([r.peluang_24_min, r.peluang_24_maks], [yi, yi], color=col, lw=2, solid_capstyle="round", alpha=0.85)
        ax.plot(r.peluang_24_jika_ikut, yi, "o", ms=6.2, color=col, mec=SURFACE, mew=1.5, zorder=3)
        ax.text(1.01, yi, f"{r.peluang_24_jika_ikut:.0%}", va="center", ha="left", fontsize=7.4, color=INK2,
                transform=ax.get_yaxis_transform())
    ax.set_yticks(y, p.panggilan, fontsize=7.6)
    ax.set_xlim(0, 1)
    ax.set_ylim(-1, len(p) + 2.2)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    ax.set_xlabel("Peluang masuk 24 besar JIKA ikut SSK berikutnya (titik = rata-rata berbobot 3 keluarga, garis = terendah–tertinggi dari 18 skenario)",
                  fontsize=8.3)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    handles = [plt.Line2D([], [], color=BLUE, marker="o", lw=2, ms=6, label="24 besar SSK 2024"),
               plt.Line2D([], [], color=ORANGE, marker="o", lw=2, ms=6, label="di luar 24 besar / belum ikut 2024")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, -0.045), ncol=2, frameon=False, fontsize=8.5)
    fig.suptitle("Zona 24 besar SSK berikutnya: perkiraan dari data X, gift live, dan hasil SSK 2024", x=0.01, ha="left",
                 fontsize=12, color=INK)
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    fig.tight_layout()
    REP.mkdir(exist_ok=True)
    fig.savefig(REP / "fig_zona24_peluang.png", dpi=200, facecolor=SURFACE)
    plt.close(fig)


def main():
    pred = pd.read_csv(RES / "prediksi_zona24.csv")
    _v52 = RES.parent / "hasil_v52" / "prediksi_zona24.csv"  # pembanding: model dengan sebaran like (X_SPREAD = True)
    spread_alt = (pred.nama.map(pd.read_csv(_v52).set_index("nama").peluang_24_jika_ikut) if _v52.exists()
                  else pd.Series(np.nan, index=pred.index))
    bt = pd.read_csv(RES / "backtest_2024.csv")
    hist = pd.read_csv(RES / "riwayat_persistensi.csv")
    cal = pd.read_csv(RES / "kalibrasi_lambda.csv")
    sc = pd.read_csv(RES / "skenario.csv")
    grad = pd.read_csv(RES / "umumkan_lulus.csv")
    summ = json.loads((RES / "ringkasan.json").read_text(encoding="utf-8"))
    feat = pd.read_csv(HERE / "fitur_member.csv")
    old = REP / "fig_zona24_rentang.png"
    if old.exists():
        old.unlink()
    chart(pred)

    wb = Workbook()
    wb.remove(wb.active)
    A, B = summ["backtest_2024"]["A"], summ["backtest_2024"]["B"]
    lam = summ["lambda_rentang_tanpa_mention"]
    pr = summ["laju_keluar_per_tahun"]
    lam_new = summ["lambda_rentang_dengan_mention"]
    AM, BM = summ["backtest_2024"]["AM"], summ["backtest_2024"]["BM"]
    GK, GR, GS = summ["backtest_2024"]["GK"], summ["backtest_2024"]["GR"], summ["backtest_2024"]["GS"]
    kg, dg, bw = summ["kalibrasi_gift"], summ["diagnostik_gift"], summ["bobot_keluarga"]
    n_tegas, n_all = summ["zona_tegas_tiga_keluarga"], summ["jumlah_dimodelkan"]
    pct_ = lambda v: f"{v:.0%}"  # noqa: E731
    _gn = grad.sort_values("panggilan").panggilan.tolist()
    grad_names = ", ".join(_gn[:-1]) + " & " + _gn[-1] if len(_gn) > 1 else "".join(_gn)
    grad_when = "; ".join(f"{r.panggilan} ({r.catatan})" for r in grad.itertuples())
    info = [
        ("Model zona 24 besar SSK JKT48 berikutnya (versi 5.1, 30 Nov 2026: gift live 2024 + 2026; Lily umumkan lulus → tidak dihitung; sebaran like hanya pembanding)", ""),
        ("Untuk apa", "Perkiraan peluang tiap member aktif masuk 24 besar Senbatsu Sousenkyo berikutnya dari data yang kita "
                      "punya: hasil SSK 2024, metrik X member (like, frekuensi post, mention fans), gift live IDN/Showroom "
                      "2026, dan riwayat SSK 2014–2019. Versi sementara: SSK berikut belum diumumkan."),
        ("Cara membaca", "Pakai kolom 'peluang_24_jika_ikut' dan zonanya = rata-rata berbobot TIGA keluarga: (1) X tanpa mention "
                         f"(8 skenario, bobot {pct_(bw['tanpa_mention'])}), (2) X dengan mention (8 skenario, {pct_(bw['dengan_mention'])}), "
                         f"(3) senior + gift live (2 skenario, {pct_(bw['gift'])}). Bobot gift lebih kecil adalah keputusan penilaian: "
                         "buktinya lebih tipis. Angka itu = peluang masuk 24 besar SEANDAINYA member tersebut ikut. "
                         "'peluang_24_tanpa_syarat' sudah memperhitungkan kemungkinan lulus/mundur. Rentang terendah–tertinggi = "
                         "rentang antar 18 skenario. Kepekaan bobot: 'peluang_24_tanpa_gift' (bobot gift 0 = cara versi 3) dan "
                         "'peluang_24_bobot_gift_1per3'. Ketergantungan pada λ: kolom peluang_bila_lambda_0 / _0.8."),
        ("Zona tegas", "Tiga ukuran kepastian zona: (a) 'zona_tegas_tanpa_gift' = zona sama tanpa & dengan mention "
                       f"({summ['zona_tegas_tanpa_gift']} dari {n_all}); (b) 'zona_tegas_3_keluarga' = sama di ketiga keluarga "
                       f"({n_tegas}); (c) 'zona_stabil_bobot_gift' = zona sama untuk bobot gift 0, 1/4, dan 1/3 "
                       f"({summ['zona_stabil_bobot_gift_0_sd_1per3']}). Turunnya (b) bukan tanda model memburuk: dua sumber data "
                       "(X dan gift) tidak sepakat untuk member tersebut, jadi zonanya memang belum pasti. Kolom 'dekat_batas_zona' "
                       "menandai peluang yang hanya ±3 poin dari batas zona."),
        ("Gift live (versi 5)", "Data per live IDN & Showroom Jan 2024 – Nov 2026 (dikirim user; sumber fanmade, gift Showroom "
                                "dirata-rata ke IDR oleh situs; 28 baris dobel dihitung sekali). Fitur = MEDIAN gift per live "
                                "(tahan live 'paus'), gift Showroom disetarakan ke IDN dengan median per platform. Dua jendela: "
                                "LATIH = pra-voting 1 Jan – 31 Agu 2024 (diukur SEBELUM hasil), RAMAL = 1 Jan – akhir data 2026. "
                                "Member dengan < 5 live di jendela diisi rata-rata generasinya; gift dari sedikit live ditarik ke rata-rata angkatan (faktor n ÷ (n + 10), versi 5.1). Keluarga ini: suara 2024 ~ senior "
                                f"(gen ≤ 9) + gift 2024, pada {GK['n_latih']} kandidat 2024 yang ada di data live ({GK['masuk24_latih']} masuk 24 besar; "
                                "11 kandidat yang sudah keluar tidak ada di data). Gift 2026 mentah disetarakan ke skala 2024 lewat "
                                f"{summ['gift_data']['anchor_n']} member yang punya data di kedua jendela (korelasi peringkat gift 2024 vs 2026 "
                                f"{id_(summ['gift_data']['spearman_gift_2024_vs_2026_anchor'])}). Di semua member gift tidak membedakan siapa yang "
                                "masuk 24 besar (senior bergift lebih kecil tapi yang masih aktif semuanya masuk); DI DALAM generasi gift "
                                f"pembeda terkuat (AUC {id_(dg['auc_dalam_generasi_latih'])} pada {dg['pasangan_dalam_generasi']} pasangan). Dua varian: gift dalam "
                                "generasi (kohort ≤9, 10–11, 12, 13, 14) dan gift mentah (level apa adanya). Gift TIDAK mengurutkan "
                                f"besar suara di dalam 24 besar (di antara {dg['n_muda_masuk24']} member muda yang masuk 2024, korelasi gift vs "
                                f"suara {id_(dg['spearman_gift_vs_suara_muda_masuk24'])}) dan bukan ukuran 'uang yang bisa dihabiskan'."),
        ("Zona", "Sangat mungkin ≥90% · Cenderung masuk 70–90% · Persaingan ketat 30–70% · Perlu lonjakan 10–30% · "
                 "Berat <10%. 'Perlu lonjakan' bukan mustahil: di uji 2024 (model like saja), 3 dari 13 kandidat "
                 "berpeluang 10–30% tetap masuk 24 besar (#15, #20, #24)."),
        ("Kekuatan X", "Median like per post milik member (Original + Quote) dan jumlah post per bulan. 2024: masa "
                       "pra-voting 17 Des 2023 – 31 Agu 2024. Kini: 22 Okt 2025 – ±8 Okt 2026 (post <14 hari dibuang)."),
        ("Sebaran like (pembanding, TIDAK di hasil utama)", "log10((p90 like + 1) ÷ (median like + 1)): seberapa jauh post terlaris di atas post "
                                     "biasa. Pada median like yang sama, like yang naik-turun tajam (sesekali viral, biasanya sepi) = lebih "
                                     "banyak pengunjung, lebih sedikit fans inti; di uji 2024 menambahkannya ke keempat spesifikasi X "
                                     "memperbaiki Brier (BM 0,123 → 0,110), bukan efek tren pertumbuhan akun, dan tetap ada di dalam "
                                     "generasi. TIDAK dipakai di hasil utama (keputusan 30 Nov 2026): dipilih dari 12 variabel X setelah "
                                     "melihat data 2024 (uji jadi terlalu optimistis), dari satu SSK, kurang stabil 2024→kini (0,58), dan "
                                     "menggeser hasil rata-rata 7,5 poin (gen 13 −0,9 kursi, ekstrapolasi). Kolom "
                                     "'peluang_bila_sebaran_like_dihitung' = hasil dengan sebaran like (hasil_v52/), untuk melihat member yang peka."),
        ("Mention fans", "Akun unik yang menyebut @member per hari (tanpa reply/RT), dijumlah 19 hari, dikurangi hari puncak "
                         "(ulang tahun/event). Kini: 26 Okt – 13 Nov 2026 dari tab Sheets mentions_daily dashboard harian. "
                         "2024: 13 jendela 19 hari pra-voting (17 Des 2023 – 19 Agu 2024). Posisi mention member jauh kurang "
                         f"stabil 2024→kini ({id_(summ['kappa_mention_rerata_jendela'])}) dibanding like "
                         f"({id_(summ['transisi_x']['log_med_like']['kappa_all'])}); data 2024 diambil di masa kampanye."),
        ("Uji di SSK 2024", f"Leave-one-out pada 43 kandidat. Like: AUC {id_(A['loo_auc_masuk24'])}, "
                            f"{A['loo_tebakan24_benar']:g}/24. Like + post: AUC {id_(B['loo_auc_masuk24'])}, "
                            f"{B['loo_tebakan24_benar']:g}/24. Like + mention: AUC {id_(AM['loo_auc_masuk24'])}, "
                            f"{id_(AM['loo_tebakan24_benar'])}/24. Like + post + mention: AUC {id_(BM['loo_auc_masuk24'])}, "
                            f"{id_(BM['loo_tebakan24_benar'])}/24 (rata-rata 13 jendela). Kemungkinan besar terlalu "
                            "optimistis: X diukur di siklus yang sama dengan suaranya. Untuk SSK berikut model sendiri "
                            f"memperkirakan ±{id_(summ['perkiraan_tebakan_benar_dari_24'])} dari 24 tebakannya benar. "
                            f"Urutan di dalam 24 besar sulit ditebak (korelasi ±0,4). Keluarga gift ({GK['n_latih']} kandidat, {GK['masuk24_latih']} masuk; gift Jan–Agu 2024): "
                            f"senior saja AUC {id_(GS['loo_auc_masuk24'])} (±{id_(GS['loo_tebakan24_benar'])}/{GK['loo_tebakan_dari']}); senior + gift dalam generasi AUC "
                            f"{id_(GK['loo_auc_masuk24'])}, {GK['loo_tebakan24_benar']}/{GK['loo_tebakan_dari']}; senior + gift "
                            f"mentah AUC {id_(GR['loo_auc_masuk24'])}, {GR['loo_tebakan24_benar']}/{GR['loo_tebakan_dari']} — "
                            "gift diukur sebelum voting, tetapi spesifikasinya dipilih setelah melihat data 2026 dan hanya member yang bertahan ikut diuji."),
        ("Cara kerja", "1) Dari SSK 2024: seberapa besar suara bisa dijelaskan X (regresi Tobit, karena suara di luar 24 "
                       "besar tidak diumumkan). 2) SSK berikut = kekuatan X saat pra-voting nanti (dari X kini, disetarakan "
                       f"ke skala 2024 lewat {summ['jumlah_anchor_penyetaraan']} member di kedua periode, tanpa yang umumkan lulus, dan diberi ruang berubah) + sebagian 'suara di luar "
                       "X' tahun 2024. 3) Keluarga gift: suara 2024 dipetakan dari status senior + gift live pra-voting 2024; "
                       "ramalan memakai gift 2026 (gift mentah disetarakan ke skala 2024). 4) Disimulasikan ribuan kali dalam 18 skenario; hasil = rata-rata 3 keluarga."),
        ("λ (suara di luar X yang terbawa)", "Dikalibrasi ke riwayat JKT48 (korelasi suara antar-SSK, member yang dua kali "
                                            f"masuk 24 besar, jarak ±{summ['jarak_tahun_diasumsikan']} tahun = "
                                            f"{id_(summ['riwayat_korelasi_top24_per_jarak'].get(str(summ['jarak_tahun_diasumsikan'])))}; "
                                            f"hanya 2 pasang edisi, jadi kasar). Tanpa mention: λ {id_(lam[0])}–{id_(lam[1])}; "
                                            f"dengan mention: {id_(lam_new[0])}–{id_(lam_new[1])}. Keluarga gift: λ {id_(summ['lambda_rentang_gift'][0])}–{id_(summ['lambda_rentang_gift'][1])} "
                                            f"(korelasi pada λ = 0 sudah {id_(kg['korelasi_lambda0'])} ≈ riwayat"
                                            + (f"; derau dikali {id_(kg['pengali_derau'])}" if kg.get('pengali_derau') else "; tanpa pengali derau") + "). Kolom peluang_bila_lambda_0 "
                                            "(tidak ada kelebihan/kekurangan suara 2024 di luar X yang terbawa) dan _0.8 (80% terbawa; penuh = 1)."),
        ("Keikutsertaan", f"Laju keluar kandidat 2024 sampai kini ({grad_names} dihitung keluar): berperingkat "
                          f"{id_(round(pr['berperingkat'] * 100, 1))}%/tahun, lainnya "
                          f"{id_(round(pr['lain'] * 100, 1))}%/tahun; diterapkan untuk ±{summ['cakrawala_tahun']:g} tahun ke "
                          f"depan. Tidak dihitung karena sudah mengumumkan lulus: {grad_when}. Sheet 'Umumkan Lulus' memuat "
                          "peluang hipotetis seandainya HANYA member itu tetap ikut (metode sama dengan tabel utama, jadi "
                          "sebanding dengan 'peluang_24_jika_ikut')."),
        ("18 skenario", "Keluarga X (16): tanpa/dengan mention × spesifikasi (like saja / like + frekuensi post) × penyetaraan "
                        "skala (dengan / tanpa peregangan sebaran) × stabilitas X (satu angka / per generasi; generasi 13–14 "
                        "diberi ruang naik seperti pola gen-12 2024→kini). Keluarga gift (2): gift dalam generasi / gift mentah. "
                        f"Bobot: tanpa mention {pct_(bw['tanpa_mention'])}, dengan mention {pct_(bw['dengan_mention'])}, gift {pct_(bw['gift'])}."),
        ("Tidak dimodelkan", ", ".join(summ["tidak_dimodelkan_tanpa_akun_x"]) + ": trainee tanpa akun X resmi — tidak "
                             "masuk tabel utama; keluarga gift (tak butuh X) memberi perkiraan kasar terpisah di sheet 'Tanpa Data X': "
                             f"bila ke-{len(summ['tidak_dimodelkan_tanpa_akun_x'])}-nya ikut, bersama-sama ±{id_(round(summ['tanpa_data_x_kursi_keluarga_gift'], 1))} kursi "
                             f"(menurut keluarga gift saja), yang bisa menurunkan peluang member lain sampai "
                             f"±{round(summ['tanpa_data_x_pergeseran_maks_member_lain'] * 100 * bw['gift'])}–"
                             f"{round(summ['tanpa_data_x_pergeseran_maks_member_lain'] * 100)} poin. "
                             "Sebagai pembanding, di SSK 2024 tiga member gen-12 (generasi terbaru saat itu) masuk 24 besar: "
                             "Lana #15, Erine #18, Delynn #24."),
        ("Batasan", "Hanya satu SSK modern (2024) untuk belajar. Like & mention kemungkinan mengukur LUAS basis fans, bukan "
                    "dompetnya; sisa suara yang tak terjelaskan X bisa dari pembeli besar, fans di luar X, atau fanbase "
                    "terorganisasi (contoh Feni 2024: median like ±7 ribu, suara 219.616). Semua jendela 2024 sudah masa "
                    "kampanye, jendela kini bukan; di 2024 like & mention hampir selalu searah, jadi kombinasi kini yang "
                    "tidak searah (kolom di_luar_jangkauan_2024) belum teruji. Kelulusan baru, posisi single/senbatsu, dan "
                    "aturan vote baru bisa mengubah hasil. Peringkat median & rentangnya sangat tidak pasti — pakai zona. "
                    "Gift: kandidat 2024 yang sudah keluar tidak ada di data live (uji hanya pada yang bertahan); data IDN Feb, Mar, Mei 2024 tipis; kontrol senior diperlukan (tanpanya gift tak menambah informasi); "
                    "bukti dalam generasi bertumpu pada 7 member muda yang masuk 24 di 2024 (CI lebar); dalam verifikasi "
                    "independen gift belum terbukti menambah informasi di atas mention X 2024; gift 2024 dan 2026 hanya cukup stabil "
                    "(korelasi peringkat ±0,6), jadi perubahan dukungan sampai SSK berikut tetap besar. Efek senior di keluarga gift "
                    f"(13 senior ±{id_(round(summ['kursi_senior_gen_le9']['keluarga_gift'], 1))} kursi) berasal dari satu edisi "
                    "(semua senior 2024 yang masih aktif masuk 24); riwayat 2014–2019 menunjukkan 1–2 member mapan biasanya keluar 24 besar per "
                    "edisi — keluarga X lebih dekat ke riwayat."),
        ("Cara memperbaiki", "Teruskan pengumpulan mention harian (jendela makin panjang). Ulangi model begitu SSK "
                             "diumumkan, memakai jendela kampanye yang setara. Bandingkan komposisi akun pemberi mention "
                             "2024 vs kini (data mentah di volume Railway). Tambah data penjualan tiket exclusive "
                             "(stockcheckerv2) sebagai proxy dompet. Gift: kumpulkan terus per live; saat SSK diumumkan, bandingkan "
                             "gift masa kampanye dengan hasil sementara."),
        ("Etika", "Untuk analisis internal. Jangan publikasikan daftar 'member di luar zona' atau selisih suara per member "
                  "sebagai penilaian member; jangan dipakai untuk menggiring fans membeli suara. Nominal gift per member "
                  "tidak ditampilkan di sini (hanya posisi relatif dalam generasi) karena total satu member bisa berasal dari "
                  "segelintir orang."),
        ("Sumber & skrip", "Wikipedia 'JKT48 single's members election' dan 'List of JKT48 members'; jkt48.preset.id (gift live); data X proyek "
                           "x-jkt48-metrics; mention harian dashboard (Google Sheets); roster members.csv. Skrip: "
                           "ssk_next/fetch_history.py, fetch_mentions_sheet.py → build_features.py → analyze_gift.py (telaah) → model_zona24.py → "
                           "make_report.py."),
    ]
    ws = wb.create_sheet("Baca Dulu")
    for k, v in info:
        ws.append([k, v])
    ws["A1"].font = Font(bold=True, size=14, color="1F3864")
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 1).font = Font(bold=True)
        ws.cell(r, 2).alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(r, 1).alignment = Alignment(vertical="top", wrap_text=True)
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 115

    pred["catatan"] = [note(r) for r in pred.itertuples()]
    nm = feat.set_index("nama")
    scen_cols = [c for c in pred.columns if c.startswith("skenario_")]
    out = pd.DataFrame({
        "urut": pred.urut, "panggilan": pred.panggilan, "nama": pred.nama, "generasi": pred.generasi, "tim": pred.tim,
        "zona": pred.zona, "peluang_24_jika_ikut": pred.peluang_24_jika_ikut,
        "peluang_terendah_antar_skenario": pred.peluang_24_min, "peluang_tertinggi_antar_skenario": pred.peluang_24_maks,
        "stabil_di_atas_50%": pred["stabil_di_atas_50%"], "peluang_24_tanpa_syarat": pred.peluang_24_tanpa_syarat,
        "peluang_ikut": pred.peluang_ikut, "bergantung_asumsi_lambda": pred.bergantung_dompet_2024,
        "peluang_bila_lambda_0": pred.peluang_bila_lambda_0, "peluang_bila_lambda_0.8": pred["peluang_bila_lambda_0.8"],
        "peluang_bila_lambda_0.1-0.3": pred["peluang_bila_lambda_0.1-0.3"],
        "peluang_bila_sebaran_like_dihitung": spread_alt,
        "peringkat_2024": pred.rank_2024, "suara_2024": pred.suara_2024,
        "median_like_2024_pra_voting": pred.x24_med_like, "median_like_kini": pred.xnow_med_like,
        "post_per_bulan_kini": pred.xnow_post_per_bulan, "z_like_2024": pred.z_like_2024, "z_like_kini": pred.z_like_kini,
        "mention_akun_hari_19hr_kini": pred.mnow_akun_hari_pangkas, "porsi_hari_puncak_mention": pred.mnow_porsi_hari_puncak,
        "z_mention_2024": pred.z_mention_2024, "z_mention_kini": pred.z_mention_kini,
        "peluang_24_tanpa_mention": pred.peluang_24_tanpa_mention, "peluang_24_dengan_mention": pred.peluang_24_dengan_mention,
        "selisih_karena_mention": pred.selisih_karena_mention, "zona_tanpa_mention": pred.zona_tanpa_mention,
        "zona_dengan_mention": pred.zona_dengan_mention,
        "live_di_jendela_gift": pred.n_live_jendela_gift, "z_gift_dalam_generasi": pred.z_gift_dalam_kohort,
        "gift_diisi_rata2_generasi": pred.gift_diimputasi, "peluang_24_tanpa_gift": pred.peluang_24_tanpa_gift,
        "peluang_24_keluarga_gift": pred.peluang_24_keluarga_gift, "peluang_24_senior_saja": pred.peluang_24_senior_saja,
        "pergeseran_karena_gift": pred.pergeseran_karena_gift, "zona_tanpa_gift": pred.zona_tanpa_gift,
        "zona_keluarga_gift": pred.zona_keluarga_gift, "zona_tegas_3_keluarga": pred.zona_tegas,
        "zona_tegas_tanpa_gift": pred.zona_tegas_tanpa_gift, "peluang_24_bobot_gift_1per3": pred.peluang_24_bobot_gift_1per3,
        "zona_stabil_bobot_gift": pred.zona_stabil_bobot_gift, "dekat_batas_zona": pred.dekat_batas_zona,
        "porsi_live_showroom_jendela_gift": pred.porsi_showroom_gift,
        "di_luar_jangkauan_2024": pred.di_luar_jangkauan_2024,
        "follower_kini": [nm.loc[n, "follower_kini"] for n in pred.nama],
        "peringkat_median_SANGAT_TIDAK_PASTI": pred.peringkat_median,
        "rentang_peringkat_80%": pred.peringkat_p10.astype(int).astype(str) + "–" + pred.peringkat_p90.astype(int).astype(str),
        **{c.replace("skenario_", "skn: "): pred[c] for c in scen_cols},
        "catatan": pred.catatan})
    pct = ["peluang_24_jika_ikut", "peluang_terendah_antar_skenario", "peluang_tertinggi_antar_skenario",
           "peluang_24_tanpa_syarat", "peluang_ikut", "peluang_bila_lambda_0", "peluang_bila_lambda_0.8",
           "peluang_bila_lambda_0.1-0.3", "peluang_bila_sebaran_like_dihitung", "peluang_24_tanpa_mention", "peluang_24_dengan_mention", "porsi_hari_puncak_mention",
           "peluang_24_tanpa_gift", "peluang_24_keluarga_gift", "peluang_24_senior_saja", "pergeseran_karena_gift",
           "peluang_24_bobot_gift_1per3", "porsi_live_showroom_jendela_gift"] + \
        [c.replace("skenario_", "skn: ") for c in scen_cols]
    sheet(wb, "Prediksi Zona 24", out, widths={"nama": 22, "catatan": 50, "zona": 17}, pct=pct, zone_col="zona",
          wrap=("catatan",))

    g = grad.rename(columns={"rank_2024": "peringkat_2024"})
    sheet(wb, "Umumkan Lulus", g, widths={"nama": 22, "catatan": 52, "metode": 60},
          pct=("peluang_24_bila_tetap_ikut", "peluang_24_min", "peluang_24_maks"), wrap=("catatan", "metode"))
    nox = pd.read_csv(RES / "tanpa_data_x.csv")
    nox["perkiraan_kasar_keluarga_gift"] = pd.cut(nox.peluang_24_keluarga_gift_jika_ikut, [-0.01, 0.2, 0.45, 1.01],
                                                  labels=["rendah (<20%)", "sedang (20–45%)", "tinggi (>45%)"]).astype(str)
    nox["z_gift_kohort"] = nox.z_gift_kohort.round(2)
    nox = nox[["panggilan", "nama", "generasi", "n_live_gift", "z_gift_kohort", "perkiraan_kasar_keluarga_gift", "keterangan"]] \
        .rename(columns={"n_live_gift": "live_di_jendela_gift", "z_gift_kohort": "z_gift_dalam_generasi"})
    nox["keterangan"] = ("tanpa akun X resmi — hanya keluarga gift (senior + gift); pita kasar, bukan peluang presisi; bersama-sama "
                         f"±{id_(round(summ['tanpa_data_x_kursi_keluarga_gift'], 1))} kursi bila semua ikut")
    sheet(wb, "Tanpa Data X", nox, widths={"keterangan": 70, "nama": 22, "perkiraan_kasar_keluarga_gift": 22})

    bt2 = bt.rename(columns={"rank_2024": "peringkat_2024", "x24_med_like": "median_like_pra_voting",
                             "x24_n_post": "jumlah_post", "x24_post_per_bulan": "post_per_bulan"})
    bt2["masuk_24_sebenarnya"] = bt2.peringkat_2024.notna().astype(int)
    bt2 = bt2.sort_values("prediksi_loo_A", ascending=False)
    sheet(wb, "Uji 2024 (LOO)", bt2, widths={"nama": 22}, pct=("peluang_loo_A", "peluang_loo_B"))
    btg = pd.read_csv(RES / "backtest_2024_gift.csv").drop(columns=["gift_median_per_live"], errors="ignore") \
        .rename(columns={"rank_2024": "peringkat_2024", "z_gift_kohort": "z_gift_dalam_generasi", "n_live_gift": "live_di_jendela_gift"})
    btg["masuk_24_sebenarnya"] = btg.peringkat_2024.notna().astype(int)
    sheet(wb, "Uji 2024 Gift (LOO)", btg.sort_values("prediksi_loo_GK", ascending=False), widths={"nama": 22},
          pct=("peluang_loo_GK", "peluang_loo_GR", "peluang_loo_GS"))
    calrows = []
    for s in ("A", "B", "GK", "GR"):
        for r in summ["backtest_2024"][s]["kalibrasi_loo"]:
            calrows.append({"model": s, **r})
    sheet(wb, "Kalibrasi Uji 2024", pd.DataFrame(calrows), widths={"bin": 14}, freeze="B2")
    sheet(wb, "Riwayat SSK", hist.rename(columns={"pearson_log_suara": "korelasi_log_suara"}), freeze="B2")
    sheet(wb, "Kalibrasi λ", cal, freeze="B2")
    sheet(wb, "Skenario", sc, widths={"skenario": 36}, freeze="B2")
    XLSX.parent.mkdir(exist_ok=True)
    wb.save(XLSX)
    print("ok", XLSX, REP / "fig_zona24_peluang.png")


if __name__ == "__main__":
    main()
