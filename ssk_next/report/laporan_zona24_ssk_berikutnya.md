# Model Zona 24 Besar SSK JKT48 Berikutnya

Laporan ini memperkirakan peluang tiap member aktif masuk 24 besar Senbatsu Sousenkyo berikutnya. Datanya dari empat sumber:
- hasil SSK 2024,
- metrik X member (like, frekuensi post, sebaran like, mention dari fans),
- gift live IDN dan Showroom 2024–2026,
- riwayat SSK 2014–2019.

Ini versi 5.2 (28 November 2026). Baru di versi ini: **sebaran like** (seberapa jauh post terlaris di atas post biasa) masuk ke keempat spesifikasi X. Keluarga gift belajar dari gift live **sebelum voting 2024**, meramal dari gift **sepanjang 2026**, dan kurang mempercayai gift member yang live-nya sedikit (versi 5.1). Lily tidak dihitung karena mengumumkan akan segera lulus (versi 4.1). Data mention 26 Okt – 13 Nov 2026. SSK berikutnya belum diumumkan.

## Ringkasan

- **Peluang dihitung "jika ikut".** Angka utama adalah peluang masuk 24 besar *seandainya* member itu ikut SSK berikutnya. Kemungkinan lulus atau mundur dihitung terpisah.
- **Hasil utama adalah rata-rata berbobot tiga keluarga model:**
  - X tanpa mention (bobot 3/8);
  - X dengan mention (bobot 3/8);
  - senior + gift live (bobot 1/4).
  - Bobot gift tetap 1/4 (keputusan penilaian, dipertahankan di versi 5 walaupun uji gift kini lebih kuat); Excel juga memuat hasil dengan bobot 0 (= cara versi 3, tanpa gift) dan 1/3.
- **Seberapa pasti zonanya, dilihat dari tiga ukuran:**
  - **35 dari 47 member** zonanya sama tanpa dan dengan mention.
  - **17 member** zonanya sama di ketiga keluarga.
  - **35 member** zonanya tidak berubah, berapa pun bobot gift (0, 1/4, atau 1/3).
  - Angka 17 yang lebih kecil bukan tanda model memburuk. Untuk member lain, data X dan data gift memang tidak sepakat.
- **18 member berpeluang ≥70%.** Jumlah peluang mereka 15,8: kalau semuanya ikut, rata-rata sekitar 16 dari 18 masuk, tapi tidak bisa ditentukan siapa yang meleset. Sekitar 8–10 kursi lain terbuka.
  - Zona *sangat mungkin* (≥90%): Christy, Freya, Oniel, Gita, Fiony, Muthe, Marsha. Muthe dan Marsha hanya tipis di atas 90% (92%), jadi masih di tepi zona.
  - Feni dan Jessi tepat di bawah batas (89,7%), sehingga tercatat di *cenderung masuk*.
  - Erine ada di *cenderung masuk* (89%); tanpa gift ia di *sangat mungkin* (96%). Gift-nya tinggi di generasinya, tetapi keluarga gift memberi semua member non-senior baseline yang jauh lebih rendah daripada senior.
- **19 member tetap di atas 50% di kedelapan belas skenario.** Rata-rata sekitar 3 dari mereka tetap diperkirakan meleset.
- **19 dari 20 member 24 besar 2024 yang masih aktif ada di 24 teratas model** (urutan peluang tanpa syarat); Lana (#15 di 2024) tepat di luarnya, di urutan 25.
  - Di sekitar batas 24 kursi peluangnya rapat: Kimmy, Aralie, Lana, Trisha, dan Danella berselisih sekitar 9 poin (44–52% tanpa syarat).
  - Siapa yang tercakup di 24 teratas berganti tergantung ukuran peluang yang dipakai (jika ikut atau tanpa syarat).
  - Pendatang baru di 24 teratas: Oline, Anindya, Nala, Kimmy, Aralie.
- **Generasi 13 diperkirakan mendapat sekitar 2 kursi:** 2,1 kursi bila semua ikut, 1,6 setelah kemungkinan mundur dihitung. Di versi 5.1 angkanya 2,9; turunnya karena like gen 13 paling naik-turun (lihat temuan sebaran like), dan angka ini ekstrapolasi karena gen 13 belum punya data 2024.
- **Indah, Nachia, dan Lily tidak dihitung** (angka di poin ini dihitung di versi 4.1). Indah dan Nachia sudah mengumumkan lulus pada Oktober 2026. Lily mengumumkan akan segera lulus pada 26 November 2026 (info user), jadi kemungkinan besar tidak ikut SSK berikutnya; di versi 4 ia masih dihitung (61%, zona *persaingan ketat*).
  - Keluarnya Lily menaikkan peluang *jika ikut* **semua** member lain, rata-rata sekitar 2 poin: kira-kira 1,2 poin karena satu pesaing hilang, dan 0,7 poin karena Lily ikut dihitung sebagai kandidat 2024 yang keluar (laju keluar kandidat tak berperingkat naik dari 19% ke 21% per tahun). Kenaikan terbesar sekitar 3–5 poin (Lana). Peluang *tanpa syarat* naik rata-rata sekitar 1 poin dan sedikit turun untuk beberapa kandidat 2024 tak berperingkat (misalnya Oline), karena laju keluar mereka sendiri ikut naik.
  - Seandainya hanya Indah yang tetap ikut, peluangnya sekitar 98%; untuk Lily sekitar 60%, hampir sama dengan angkanya di versi 4.
- **Yang diubah oleh data gift:**
  - Zona 8 member berubah dibanding hasil tanpa gift (bobot 0, cara versi 3); misalnya Erine dan Anindya turun dari *sangat mungkin*, Ekin naik ke *persaingan ketat*.
  - Sembilan member bergeser ≥10 poin: Nala −13, Lia −12, Anindya −11, Danella −11, Lyn −10, Lulu +10, Jemima +10, Heidi +11, Ekin +13.
  - Kursi 13 senior naik dari 11,3 ke 11,6.
- **Sebaran like (temuan, versi 5.2):** pada median like yang sama, member yang like-nya **naik-turun tajam** (sesekali post viral, biasanya sepi) mendapat suara lebih sedikit di 2024. Like dari post viral lebih banyak datang dari pengunjung, bukan fans inti.
  - Ukurannya: like post terlaris (persentil 90) dibanding like post biasa (median).
  - Menambahkannya memperbaiki uji 2024 di keempat spesifikasi X (Brier 0,123 → 0,110 untuk like + post + mention), dan korelasi urutan di dalam 24 besar naik dari ±0,4 ke ±0,55.
  - Bukan efek akun yang sedang tumbuh (versi yang dikoreksi tren hampir identik, korelasi 0,98), dan efeknya tetap ada di dalam satu generasi (gen 12 −0,62; gen 11 −0,69; senior −0,28 terhadap sisa suara).
  - Dibanding versi 5.1, hasil bergeser rata-rata 7,5 poin per member. Turun paling banyak: Lana −23 (73% → 50%), Jemima −22, Intan −17, Ekin −17, Michie −15. Naik paling banyak: Danella +31, Nayla +19, Eli +17, Daisy +16, Lyn +16. Hasilnya tahan seed (selisih maksimum 0,9 poin antar dua seed).
- **Efek kelangkaan (temuan):** member yang jarang live tampak lebih "ramai" per live, karena dukungannya terkumpul di lebih sedikit live (korelasi jumlah live vs pemberi gift per live −0,62; frekuensi post vs like per post −0,82). Model kini kurang mempercayai gift dari sedikit live (misalnya Kimmy, hanya 5 live di 2026). Menambahkan frekuensi live sebagai fitur untuk generasi muda arahnya benar, tapi tidak menaikkan ketepatan di uji 2024, jadi hanya dipakai sebagai pembanding.
- **Perkiraan ketepatan:**
  - Di uji SSK 2024, model menebak benar 20–21 dari 24. Angka itu kemungkinan besar terlalu optimistis.
  - Untuk SSK berikutnya, model sendiri memperkirakan **sekitar 17–18 dari 24** (17,5) tebakannya benar.
  - Urutan di dalam 24 besar tidak bisa ditebak dengan andal, jadi pakai zona, bukan angka peringkat.

![Peluang masuk 24 besar per member](fig_zona24_peluang.png)

## 1. Data

| Sumber | Isi | Dipakai untuk |
|---|---|---|
| Hasil SSK 2024 (Wikipedia, dicek ulang baris per baris) | Suara final 24 besar, hasil sementara 1 & 2, 51 kandidat | Label untuk melatih model |
| Riwayat SSK 2014–2019 (Wikipedia) | Suara final 16–32 besar per edisi | Seberapa bertahan kekuatan suara antar-SSK |
| Tweet member periode SSK 2024 | 43 kandidat, 17 Des 2023 – 31 Agu 2024 (pra-voting) | Kekuatan X saat itu |
| Mention fans periode SSK 2024 | 43 kandidat, 13 jendela 19 hari (17 Des 2023 – 19 Agu 2024); akun fans di-hash | Kekuatan mention saat itu |
| Tweet member setahun terakhir | 50 member aktif, 22 Okt 2025 – ±8 Okt 2026 | Kekuatan X kini |
| Mention fans kini (dashboard harian, tab Sheets `mentions_daily`) | 50 member, 26 Okt – 13 Nov 2026 (19 hari lengkap) | Kekuatan mention kini |
| Gift live IDN & Showroom per live (rekap dari user, sumber fanmade) | 13.955 live Jan 2024 – Nov 2026 dari 58 member (28 baris dobel dihitung sekali). Jendela latih 1 Jan – 31 Agu 2024: 2.002 live, 40 member. Jendela ramal 2026: 6.440 live, 58 member | Keluarga senior + gift |
| Roster `members.csv` | 58 member aktif (8 trainee belum punya akun X) | Daftar calon |

**Ukuran yang dipakai:**
- **Kekuatan X:** median like per post milik member (Original + Quote), ditambah frekuensi posting di sebagian skenario. Post yang umurnya kurang dari 14 hari tidak dihitung karena likenya belum matang.
- **Sebaran like (versi 5.2):** log10((like persentil 90 + 1) ÷ (median like + 1)), dari post yang sama. Tinggi berarti like ditopang sesekali post viral; rendah berarti like stabil dari post ke post. Dipakai di semua spesifikasi X.
- **Mention:** jumlah akun unik yang menyebut @member per hari, dijumlah selama 19 hari, lalu hari puncaknya dikurangi supaya ulang tahun atau event satu hari tidak mendominasi.
  - Yang dihitung hanya tweet dan quote, tanpa reply dan retweet.
  - Query X-nya sama untuk 2024 dan kini.
- **Gift live:** median gift per live di dua jendela: **1 Jan – 31 Agu 2024** (sebelum voting, untuk melatih) dan **2026 penuh** (untuk meramal).
  - Median dipakai supaya satu-dua live dengan gift sangat besar tidak mendominasi.
  - Gift Showroom disetarakan ke skala IDN dengan median per platform di tiap jendela (Showroom ±3,0× IDN di 2024, ±1,1× di 2026).
  - Gift mentah 2026 disetarakan ke skala 2024 lewat 36 member yang punya data di kedua jendela. Urutan gift mereka cukup stabil (korelasi peringkat 0,59).
  - Member dengan kurang dari 5 live di jendela 2026 (hanya Freya) diisi rata-rata kohortnya, yang berarti netral.
  - Gift dari sedikit live kurang dipercaya: posisi gift ditarik ke rata-rata angkatan dengan faktor jumlah live ÷ (jumlah live + 10). Contohnya 5 live dipercaya sepertiga, 100 live sekitar 90%.

## 2. Uji di SSK 2024

Model dilatih ulang 43 kali. Setiap kali, satu kandidat disisihkan lalu ditebak (*leave-one-out*). Suara di luar 24 besar tidak diumumkan, jadi dipakai regresi Tobit. Model dengan mention diuji pada tiap jendela 19 hari 2024 lalu dirata-rata; rentang antar jendela ada di dalam kurung.

Semua spesifikasi di versi 5.2 juga memuat sebaran like; angka versi 5.1 (tanpa sebaran like) di dalam kurung siku.

| | Like | Like + post | Like + mention | Like + post + mention |
|---|---|---|---|---|
| AUC masuk/tidak 24 besar | 0,88 [0,87] | 0,93 [0,91] | 0,91 (0,86–0,93) [0,90] | 0,93 (0,90–0,94) [0,91] |
| Tebakan 24 besar yang benar | 20 [19] | 21 [21] | 20,7 (19–22) [19,8] | 20,8 (20–22) [20,5] |
| Korelasi urutan di dalam 24 besar | 0,54 [0,43] | 0,58 [0,40] | 0,57 [0,41] | 0,55 [0,39] |
| Brier score (tebak rata-rata = 0,25) | 0,133 [0,146] | 0,108 [0,129] | 0,125 [0,131] | 0,110 [0,123] |

Keluarga gift diuji dengan cara yang sama, memakai gift **Januari–Agustus 2024 (sebelum voting)**, pada 40 kandidat 2024 yang ada di data live (21 di antaranya masuk 24 besar):

| | Senior saja | Senior + gift dalam generasi | Senior + gift mentah |
|---|---|---|---|
| AUC masuk/tidak 24 besar | 0,83 | 0,95 | 0,96 |
| Tebakan yang benar (dari 21) | ±16* | 18 | 18 |
| Brier score | 0,138 | 0,099 | 0,093 |

*Senior saja hanya punya dua nilai, jadi AUC dan tebakannya dihitung dalam sampel (seri = 0,5); hanya Brier-nya hasil leave-one-out.

Versi 4 melatih dengan gift 2026, sesudah hasil 2024 diketahui, sehingga ujinya hanya batas atas (AUC 0,92). Dengan gift sebelum voting, uji ini kini jujur soal waktu, dan hasilnya justru sedikit lebih baik. Dua catatan tetap berlaku:
1. Spesifikasinya (median, ambang 5 live, dua varian) dipilih setelah melihat data 2026.
2. 11 kandidat 2024 yang sudah keluar (termasuk 3 yang masuk 24 besar) tidak ada di data live, jadi uji hanya pada member yang bertahan.

- **Mention menambah sangat sedikit di atas like dan frekuensi post.** Di 2024, member yang like-nya tinggi hampir selalu juga banyak disebut (korelasi 0,84), sehingga keduanya sulit dipisahkan.
- **Mention selama seluruh masa pra-voting memang sinyal kuat** (AUC 0,96 untuk jumlah mention, 0,95 untuk akun unik). Tapi itu diukur selama masa kampanye.
- **Kenapa frekuensi post ditambahkan.** Pada median like yang sama, member yang lebih sering posting bersuara sedikit lebih tinggi. Spesifikasi ini ditambahkan setelah melihat data 2024, jadi angkanya lebih optimistis lagi.
- **Sebaran like ditambahkan setelah melihat data 2024** (diuji bersama 11 variabel X lain dari data yang sama: views, reply, bookmark, RT, quote, rasio-rasionya, porsi post bergambar, porsi reply; hanya sebaran like yang konsisten menambah). Jadi angkanya juga ikut lebih optimistis.
- **Kelompok peluang rendah tetap bisa tembus.** Di model like + post + mention, 2 dari 11 kandidat berpeluang 10–30% tetap masuk 24 besar (#20, #24).
- **Ada suara yang tak terjelaskan X.** Feni punya median like sekitar 7 ribu tapi 219.616 suara. Sisa ini bisa dari pembeli besar, fans di luar X, atau fanbase terorganisasi; data ini tidak bisa membedakannya.

## 3. Cara model memperkirakan SSK berikutnya

1. **Kekuatan X saat pra-voting nanti.**
   - Diambil dari like, frekuensi post, sebaran like, dan mention kini, lalu disetarakan ke skala 2024 lewat 37 member yang ada di kedua periode.
   - Like turun sekitar separuh sejak 2024, sedangkan mention naik sekitar 2,9 kali. Penyetaraan menghapus perubahan bersama ini, tapi tidak menghapus perubahan yang berbeda antar member.
   - **Mention jauh kurang stabil daripada like.** Korelasi posisi member 2024 → kini 0,32 untuk mention, 0,58 untuk sebaran like, dan 0,77 untuk like. Karena itu mention dan sebaran like kini diberi ruang berubah lebih besar.
   - Sebaran like rata-rata naik sejak 2024 (0,30 → 0,37), paling banyak di generasi muda (gen 13 rata-rata 0,51, senior sekitar 0,33). Penyetaraan menghapus kenaikan bersama, bukan selisih antar generasi.
   - Di sebagian skenario, member mapan dan generasi muda diberi pola perubahan berbeda: gen 13–14 diasumsikan naik seperti pola gen-12 sejak 2024.
2. **Suara di luar X yang terbawa (λ).**
   - Kelebihan atau kekurangan suara 2024 dibanding perkiraan X dibawa sebagian ke SSK berikut.
   - Besarnya dikalibrasi agar korelasi suara antar-SSK sama dengan riwayat JKT48 untuk jarak sekitar 3 tahun (sekitar 0,32). Target ini hanya dari 2 pasang edisi, jadi kasar.
   - Hasilnya λ 0,25–0,45 untuk model tanpa mention dan 0,35–0,65 untuk model dengan mention (versi 5.1: 0,35–0,55 dan 0,45–0,65). Sebaran like menjelaskan sebagian sisa suara 2024, jadi bagian yang perlu dibawa sedikit lebih kecil. Tepi rentang peka derau simulasi (±0,1 antar seed). Karena mention kurang stabil, bagian yang terbawa dari 2024 harus lebih besar agar sesuai riwayat.
3. **Keluarga senior + gift (baru di versi 4; versi 5 memakai gift 2024).**
   - Suara 2024 dipetakan dari status senior (gen ≤ 9) dan gift sebelum voting 2024. Ramalan memakai gift 2026.
   - Ada dua varian:
     - **gift dalam generasi:** posisi gift member dibanding generasinya sendiri (kohort ≤9, 10–11, 12, 13, 14);
     - **gift mentah:** level gift apa adanya.
   - Dua varian dipakai karena "level" gen 13–14 tidak bisa dipastikan dari data 2024.
   - Dengan gift 2024 untuk melatih dan gift 2026 untuk meramal, keluarga ini sedikit lebih "ingat" daripada riwayat JKT48 (korelasi 0,35 vs 0,32 pada λ = 0). Jadi λ = 0 dan derau ramalannya diperbesar 1,15 kali (versi 4 butuh 1,2–1,25).
4. **Keikutsertaan.**
   - Dari 51 kandidat 2024, 14 sudah keluar atau mengumumkan lulus: 4 dari 24 yang berperingkat dan 10 dari 27 yang tidak (termasuk Lily).
   - Laju ini (sekitar 9% per tahun untuk member 24 besar 2024, sekitar 21% untuk lainnya) dipakai untuk satu tahun ke depan.
5. **Delapan belas skenario dalam tiga keluarga:**
   - X tanpa mention: 8 skenario;
   - X dengan mention: 8 skenario. Kedua keluarga X dibentuk dari like saja / like + frekuensi post (keduanya + sebaran like) × penyetaraan dengan / tanpa peregangan sebaran × stabilitas X satu angka / per generasi;
   - senior + gift: 2 skenario.

   Rata-rata tiap keluarga digabung dengan bobot 3/8, 3/8, dan 1/4.

## 4. Apa yang diubah oleh data mention

- **Pengukuran 19 hari itu sendiri stabil.** Separuh awal dan separuh akhir jendela memberi gambaran yang hampir sama (korelasi sekitar 0,92).
- **Pergeserannya rata-rata ±5 poin persen per member.**
  - Selisih antara kedua keluarga X mencakup dua hal: data mention, dan λ yang lebih besar di keluarga dengan mention.
  - Untuk member yang peka λ di keluarga X (Lana, Feni, Jessi, Muthe, Ella, Michie, Raisha, Cynthia, Lyn), sebagian besar selisihnya berasal dari λ, bukan dari mention. Daftar member yang peka λ di hasil utama versi 5 ada di §6.
  - Sekitar 8 member bergeser ≥10 poin (nama di tepi ambang 10 poin berganti antar seed).
  - Sekitar 12 member zonanya berbeda antara keluarga tanpa dan dengan mention.
- **Arah perubahan:**
  - **Turun:** umumnya member mapan generasi 7–10 yang like-nya masih lumayan, tapi posisi mention-nya relatif tertinggal. Jumlah mention mereka naik lebih lambat daripada kenaikan rata-rata sekitar 2,9 kali. Contohnya Eli 91% → 80%, Olla 75% → 64%, Lulu 59% → 48%, Raisha 66% → 54%, Lyn 68% → 56%.
  - **Naik:** gen 13 yang ramai disebut walau like per post masih rendah. Contohnya Ekin 14% → 28%, Intan 36% → 48%, Jemima 7% → 17%.
- **Tingkat kepercayaan: sedang–rendah.** Tiga alasannya:
  1. Data 2024 diambil saat SSK sudah diumumkan dan fanbase sedang berkampanye, sedangkan sekarang belum.
  2. Di 2024, like dan mention hampir selalu searah. Kombinasi "like tinggi, mention rendah" (banyak senior) dan "like rendah, mention tinggi" (gen 13) belum pernah teruji terhadap suara.
     - Kombinasi like–mention 19 member berada di luar jangkauan 43 kandidat 2024.
     - Penyebabnya beragam: sebagian tidak searah (misalnya Eli, Gita, Ekin, Jemima), sebagian sangat rendah di keduanya (misalnya Rilly, Elin, Maira), dan beberapa hanya sedikit di luar batas.
  3. Data mention 2024 ditarik dua tahun kemudian (tweet yang dihapus tidak ikut), sedangkan data kini ditarik harian.
- **Hasilnya peka terhadap periode 2024 yang dijadikan patokan.**
  - Kalau patokannya jendela-jendela awal setelah pengumuman (Des 2023 – Feb 2024), sekitar 14 zona berubah dibanding keluarga tanpa mention.
  - Kalau patokannya jendela paling dekat voting (Jun – Agu 2024), sekitar 10 zona berubah.

## 5. Apa yang diubah oleh data gift live

![Gift pra-voting 2024 vs suara SSK 2024](fig_gift2024_vs_suara.png)

*Tiap titik satu kandidat SSK 2024. Sumbu datar: median gift per live Jan–Agu 2024 dibanding teman satu generasi (0 = rata-rata generasinya; nominal tidak ditampilkan). Lingkaran kosong: tidak masuk 24 besar (suaranya tidak diumumkan). Garis: regresi model senior + gift. Korelasi gift dengan masuk/tidak 24 besar: +0,69 untuk gen 10–12 (26 member), +0,40 untuk semua 40 kandidat; di antara yang masuk, gift tidak mengurutkan besar suara (−0,30).*

- **Gift adalah pembeda kuat di dalam generasi, tetapi tidak di seluruh member.**
  - **Di seluruh member, gift tidak membedakan siapa yang masuk 24 besar 2024.** Senior bergift per live lebih kecil, padahal semua senior yang masih aktif masuk.
  - **Di dalam generasi, gift adalah pembeda terkuat.** Dengan gift sebelum voting 2024 dan kohort model (gen 10–11 digabung), AUC gift 0,94 dari 65 pasangan member satu generasi. (Telaah awal dengan gift 2026: AUC 0,87, sedangkan like X hanya 0,61 kini dan 0,67 di 2024.)
  - **Karena itu, gift baru menambah informasi bila model juga tahu siapa senior.** Setelah senior dan gift masuk, like dan mention kini tidak menambah apa-apa lagi.
- **Gift cukup stabil dari waktu ke waktu.** Dalam beberapa bulan urutannya hampir sama (paruh Jul–Sep vs Sep–Nov 2026: korelasi 0,85); dari 2024 ke 2026 lebih longgar (korelasi 0,59).
- **Gift tidak mengurutkan besar suara.** Di antara 7 member muda yang masuk 24 besar 2024, gift tidak searah dengan besar suara (korelasi −0,21). Jadi gift membantu memisahkan masuk dan tidak, bukan urutan di dalam 24 besar.
- **Arah perubahan dibanding hasil tanpa gift (cara versi 3):**
  - **Naik:** senior dengan X sedang (Lulu +10, Olla +7, naik ke *cenderung masuk*) dan member muda dengan gift tinggi di generasinya (Ekin +13, Heidi +11, Jemima +10, Mikaela +8, Giaa +7, Michie +7).
  - **Turun:** member gen 10–12 yang peluang keluarga X-nya tinggi tetapi gift-nya sedang atau rendah di generasinya (Nala −13, Lia −12, Anindya −11, Danella −11, Lyn −10, Nayla −9). Erine (−7) dan Oline (−6) justru bergift tinggi di generasinya; mereka turun karena keluarga gift memberi semua member non-senior baseline jauh lebih rendah daripada senior.
  - Rata-rata pergeseran 5,0 poin per member.
- **8 trainee gen-14 tanpa akun X (baru terlihat lewat gift):**
  - Kalau kedelapannya ikut, keluarga gift memperkirakan mereka bersama-sama mengambil sekitar 2,9 kursi.
  - Itu bisa menurunkan peluang member lain sampai sekitar 2 poin di hasil utama (sampai sekitar 10 poin di keluarga gift sendiri).
  - Perkiraan per orang terlalu kasar. Di Excel hanya ditampilkan sebagai pita rendah/sedang.
- **Tingkat kepercayaan: sedang–rendah.** Alasannya:
  1. Bukti untuk member muda bersandar pada 7 orang yang masuk 24 besar 2024.
  2. Kandidat yang sudah keluar tidak ada di data live, jadi pelatihan gift hanya pada member yang bertahan.
  3. Efek senior berasal dari satu edisi, karena semua senior 2024 yang masih aktif masuk 24 (Flora, gen 8, tidak masuk tetapi sudah keluar dari grup). Di keluarga gift, 13 senior mendapat sekitar 12,4 kursi. Riwayat 2014–2019 menunjukkan 1–2 member mapan biasanya keluar 24 besar setiap edisi. Keluarga X (11,3 kursi) lebih dekat ke riwayat.
  4. Gift 2024 dan 2026 hanya cukup stabil (korelasi 0,60); data IDN Feb, Mar, dan Mei 2024 tipis. Fiony dinilai dari 19 live 2026, sebagian besar di Showroom.

## 6. Hasil per zona (peluang jika ikut, rata-rata berbobot 3 keluarga)

Tanda * berarti zonanya tidak sama di ketiga keluarga model.

| Zona | Member |
|---|---|
| **Sangat mungkin** (≥90%) | Christy 98% · Freya 98% · Oniel 98% · Gita 97% · Fiony 97% · Muthe 92% · Marsha 92%* |
| **Cenderung masuk** (70–90%) | Feni 89,7%* · Jessi 89,7%* · Erine 89%* · Kathrina 86%* · Gracie 85% · Eli 83%* · Oline 83%* · Anindya 79%* · Olla 76%* · Delynn 76%* · Nala 71%* |
| **Persaingan ketat** (30–70%) | Lia 68%* · Kimmy 67%* · Greesel 66%* · Aralie 65%* · Ella 64%* · Lulu 64%* · Trisha 57% · Danella 56%* · Raisha 53% · Lyn 52%* · Fritzy 51% · Lana 50% · Levi 50% · Nayla 49%* · Intan 47% · Cynthia 44% · Michie 42% · Virgi 34%* · Ekin 34%* · Daisy 31%* · Ribka 30%* |
| **Perlu lonjakan** (10–30%) | Heidi 24%* · Mikaela 24%* · Jemima 22%* · Rara 18% · Maira 17% · Giaa 16%* · Rilly 11%* |
| **Berat** (<10%) | Elin 9%* |

**Di tepi zona** (±3 poin dari batas, sehingga label zonanya mudah bergeser): Muthe, Marsha, Feni, Jessi, Erine, Nala, Lia, Daisy, Ribka, Rilly, Elin.

**Yang paling bergantung pada asumsi λ** terbagi dua kelompok. Angkanya adalah hasil utama dengan λ tetap di semua keluarga.
- **Terangkat oleh suara 2024 di luar X:**
  - Feni: 66% bila λ = 0, 99% bila λ = 0,8.
  - Jessi: 79% → 97%.
  - Muthe: 84% → 98%.
  - Delynn: 66% → 89%.
  - Lana: 43% → 66%.
  - Lia: 68% → 84%.
- **Tertahan olehnya:**
  - Raisha: 63% → 39%.
  - Lyn: 61% → 40%.
  - Cynthia: 52% → 33%.
  - Ella: 74% → 59%.
  - Michie: 46% → 34%.

λ = 0 berarti tidak ada kelebihan atau kekurangan suara 2024 di luar X yang terbawa. λ = 0,8 berarti 80% darinya ikut terbawa (penuh = 1). Kekuatan X sendiri dibawa terpisah.

**Dari mana efek λ datang.** Grafik pertama membandingkan suara 2024 yang "dijanjikan" X (median like + sebaran like) dengan suara sebenarnya. Panah ke atas (Feni 6,6×, Lana 2,0×) berarti dukungan jauh lebih besar daripada yang terlihat di X; λ besar menaikkan peluang mereka. Di versi 5.1 (like saja) Lana 3,3×: like Lana di 2024 sangat stabil (sebaran rendah), dan sebaran like menjelaskan sebagian kelebihan suaranya. Panah ke bawah (Ella 0,6×; Cynthia tidak masuk padahal dijanjikan tepat di atas batas) berarti sebaliknya. Michie kini dijanjikan sedikit di bawah batas. Untuk Levi, perkiraan X-nya sudah di bawah batas, jadi hasil 2024 hanya mencoret kemungkinan "kejutan besar".

![Janji X 2024 vs suara sebenarnya 2024](fig_lambda_sisa2024.png)

Grafik kedua menunjukkan ke mana janji X tiap member bergeser sampai hari ini (like + sebaran like, tanpa mention). Ella, Michie, dan Cynthia turun; **Lana turun paling jauh** (janji X ±24 ribu → ±12 ribu: like-nya kini jauh lebih naik-turun, 0,22 → 0,48); Levi naik; Oline, Aralie, Nala, Kimmy, Anindya, dan Danella naik jauh. Kami menguji apakah turunnya like member seperti Ella membuat λ "menghukum dua kali": di 20 member 24 besar 2024, sisa suara 2024 tidak berhubungan dengan perubahan like sesudahnya (korelasi −0,05). Turunnya like Ella mengikuti pola umum: member yang like-nya sangat tinggi cenderung turun, apa pun suaranya.

![Janji X 2024 ke janji X hari ini, dibanding suara 2024](fig_lambda_kini.png)

**Rentang terlebar kini milik member yang dinilai berlawanan oleh X dan gift:** Nala 24–89%, Danella 20–87%, Lyn 19–84%, Ekin 10–76%, Heidi 7–67%.

**Generasi 13 tetap salah satu ketidakpastian terbesar.** Kursinya 1,5 menurut keluarga X dan 3,7 menurut keluarga gift (versi 5.1: 2,7 di keluarga X). Rentang antar skenario:
- Intan 24–65%
- Ekin 10–76%
- Jemima 4–52%

Penentunya: apakah frekuensi post, mention, dan gift ikut dihitung, apakah gen 13 diasumsikan naik seperti pola gen-12, dan sebaran like. Like gen 13 paling naik-turun (rata-rata 0,51), tetapi belum ada data 2024 untuk gen 13, jadi efek sebaran like pada mereka adalah ekstrapolasi dari gen 10–12. Karena itu, lebih jujur menyebut "sekitar 1,5–3 kursi untuk gen-13" daripada peluang per orang.

## 7. Batasan

- **Hanya satu SSK modern (2024) untuk belajar.** Riwayat 2014–2019 dipakai hanya untuk kalibrasi.
- **Like, sebaran like, dan mention kemungkinan mengukur luas dan kedalaman basis fans, bukan dompetnya.** Gift live adalah satu-satunya sinyal belanja, tapi itu belanja di live, bukan suara. Pembeli besar dan donasi fanbase tetap tidak terlihat langsung.
- **Tidak ada data X 2024 di luar masa kampanye;** data gift 2024 baru mulai 1 Jan 2024 dan tipis di Feb, Mar, dan Mei. Model perlu diulang begitu SSK berikutnya diumumkan.
- **Data mention kini hanya agregat per hari dari Sheets.** Komposisi akun yang menyebut (umur akun, follower, fanbase atau bukan) belum bisa dibandingkan dengan 2024. Data mentahnya ada di volume Railway.
- **Data gift berasal dari situs fanmade.** Kurs Showroom ke rupiah ditentukan situs. Live Showroom hampir tidak tercatat Okt 2025 – Feb 2026 (2–13 live per bulan); belum jelas apakah member memang jarang live di Showroom atau datanya tidak tertangkap. Model tidak memakai durasi.
- **Daftar calon bisa berubah:** kelulusan baru, member yang tidak ikut, aturan vote, atau posisi single/senbatsu.
- **8 trainee tanpa akun X tidak masuk tabel utama** (Fera, Carissa, Bella, Fahira, Maxine, Jazzy, Ralyne, Sona). Hanya keluarga gift yang bisa menilai mereka. Heidi dan Rara (gen 14) ada di tabel utama, tetapi riwayat X mereka baru beberapa bulan.
- **Data training tidak lengkap.** Delapan kandidat 2024 yang tak berperingkat (sudah lulus atau mundur) tidak punya data X dan tidak ikut dilatih. Keluarga gift dilatih pada 40 kandidat yang ada di data live; 11 kandidat yang sudah keluar (termasuk Shania, Indira, Cathy yang masuk 24 besar) tidak ada.
- **Peringkat median sangat tidak pasti.** Rentang peringkatnya ada di Excel hanya sebagai pelengkap.

## 8. Cara memperbaikinya

1. **Teruskan pengumpulan mention harian dan gift per live.** Makin panjang jendelanya, makin jelas apakah pola sekarang bertahan.
2. **Ulangi model begitu SSK diumumkan,** memakai jendela kampanye yang setara dengan 2024. Data gift 2024 kini memungkinkan membandingkan gift masa kampanye 2024 (Sep–Des) dengan hasil sementara 1 dan 2; itu belum dilakukan.
3. **Bandingkan komposisi akun pemberi mention 2024 vs kini.** Data mentah per mention disimpan dashboard harian di volume Railway (`/data/daily/mentions/`); aksesnya butuh SSH key Railway.
4. **Tambahkan proxy dompet lain,** misalnya kecepatan sold out tiket exclusive dari stockcheckerv2. Di SSK 2024, MnG dan 2-shot memberi suara (lihat riset `research/01_domain_sousenkyo.md`).

*Untuk analisis internal. Jangan dipublikasikan sebagai penilaian member atau dipakai untuk menggiring fans membeli suara. Gift adalah indikator dukungan fans saat live, bukan "uang yang bisa dihabiskan"; nominal gift per member tidak ditampilkan.*

## Lampiran: menjalankan ulang

```
uv run --python 3.12 --with pandas==2.2.3 --with lxml==5.3.0 --with requests==2.32.3 python ssk_next/fetch_history.py
railway run -s jkt48-daily -- uv run --python 3.12 --with gspread==6.1.2 --with google-auth==2.35.0 \
    python ssk_next/fetch_mentions_sheet.py
uv run --python 3.12 --with numpy==2.1.3 --with pandas==2.2.3 --with openpyxl==3.1.5 python ssk_next/build_features.py
uv run --python 3.12 --with numpy==2.1.3 --with scipy==1.14.1 --with pandas==2.2.3 python ssk_next/model_zona24.py
uv run --python 3.12 --with numpy==2.1.3 --with pandas==2.2.3 --with openpyxl==3.1.5 --with matplotlib==3.9.2 \
    python ssk_next/make_report.py
uv run --python 3.12 --with numpy==2.1.3 --with scipy==1.14.1 --with pandas==2.2.3 python ssk_next/analyze_gift.py
```

Data gift model: `ssk_next/data/recap_live_2024_2026.csv` (dari user, Jan 2024 – Nov 2026). Telaah gift awal (`analyze_gift.py`) masih memakai `ssk_next/data/riwayat_live_2026.csv` dari jkt48.preset.id. Hasil disimpan di:
- `exports/JKT48_SSK_berikutnya_zona24.xlsx`;
- `ssk_next/hasil/` (CSV + `ringkasan.json`; versi 3 disimpan di `ssk_next/hasil_v3/`, versi 4 di `ssk_next/hasil_v4/`, versi 4.1 di `ssk_next/hasil_v41/`, versi 5 di `hasil_v5/`, versi 5.1 di `hasil_v51/`, versi 5.2 di `hasil_v52/`);
- grafik di folder ini.

Seed 20261115 (keluarga gift: 20261116).

**Verifikasi:**
- **Versi 1–3:** model dicek empat putaran oleh pemeriksa independen yang memakai kode sendiri. Cek fakta laporan versi 3 mendapati 44 dari 56 klaim tepat; sisanya sudah diperbaiki.
- **Versi 4:** dicek tiga putaran lagi.
  1. Data gift dihitung ulang dari nol dan cocok persis.
  2. Keluarga gift direplikasi dengan simulasi sendiri (selisih maksimum 0,02). Keluarga X dipastikan identik dengan versi 3.
  3. Kritik desain mendorong lima perbaikan sebelum hasil akhir (lalu laporan, dokumen metodologi, dan deck dicek fakta sekali lagi):
     - penyetaraan Showroom ke IDN;
     - kalibrasi derau;
     - bobot gift 1/4, bukan 1/3;
     - penggabungan kohort gen 10–11;
     - koreksi angka pembanding "senior saja" menjadi 0,82, bukan 0,63.
- **Versi 4.1 (26 Nov 2026):** satu-satunya perubahan masukan adalah Lily masuk daftar umumkan lulus; data dan seed sama.
  - Uji SSK 2024 keluarga X identik dengan versi 4. Di keluarga gift, AUC, tebakan, dan Brier juga sama; koefisiennya hanya bergeser di desimal keempat (selisih maksimum 0,0006).
  - Uji seed (3 seed per versi): jumlah per zona, enam perpindahan zona (Gita, Jessi, Muthe, Lana, Nayla, Elin), 17 member ≥70%, dan kursi gen-13 sama di ketiga seed. Rentang λ tanpa mention, pengali derau gift, dan nama di tepi ambang 10 poin berganti antar seed (derau).
  - Peluang hipotetis member yang umumkan lulus kini dihitung dengan metode tabel utama, hanya dia yang ditambahkan kembali. Cara lama (skenario dasar, semua pesaing pasti ikut, semua member lulus sekaligus) memberi angka lebih rendah: Indah 96%, Nachia 36%, Lily 39%.
  - Daftar member lulus di skrip telaah gift kini diambil dari model (sebelumnya ditulis tetap tanpa Lily).
  - Cek fakta independen tiga bahan (laporan, dokumen metodologi, deck + Excel): 682 dari 697 klaim tepat; sisanya dikoreksi.
- **Versi 5 (28 Nov 2026):** keluarga gift dilatih dengan gift Jan–Agu 2024 dan meramal dari gift 2026 penuh; keluarga X tidak berubah.
  - Data recap dicek terhadap data situs lama di periode yang sama (Jul–Nov 2026): total gift per member rasio median 1,00, korelasi peringkat median gift 0,95.
  - Uji gift 2024: AUC 0,95–0,96, 18 dari 21 benar; kalibrasi tidak lagi memerlukan pengali derau.
- **Versi 5.1 (28 Nov 2026):** gift dari sedikit live ditarik ke rata-rata angkatan (faktor n ÷ (n + 10)). Uji 2024: AUC tetap 0,95–0,96 dan Brier membaik (0,099 dan 0,093). Varian dengan frekuensi live untuk generasi muda diuji: koefisiennya positif (arah benar), tapi AUC turun ke 0,93 dan butuh pengali derau, jadi tidak dipakai di hasil utama. Kalibrasi derau gift kembali 1,15.
  - Hasil utama bergeser rata-rata 0,8 poin; jumlah per zona dan ukuran kepastian zona sama dengan versi 4.1.
- **Versi 5.2 (28 Nov 2026):** sebaran like masuk ke keempat spesifikasi X (`X_SPREAD = True` di `model_zona24.py`; `False` = versi 5.1). Keluarga gift identik dengan versi 5.1.
  - Dipilih dari 12 variabel X yang ada untuk 2024 dan kini (data dashboard harian Railway dan arsip tweet): views, reply, bookmark, RT, quote per post, rasio bookmark/like, reply/like, RT/like, like/views, porsi post bergambar, porsi reply, sebaran like. Views hampir kembar dengan like (korelasi 0,98); porsi post bergambar berhubungan dengan suara tapi memperburuk tebakan; follower tidak punya angka 2024.
  - Uji: Brier membaik di keempat spesifikasi (0,146 → 0,133; 0,129 → 0,108; 0,131 → 0,125; 0,123 → 0,110), koefisien negatif di semua (−0,12 sampai −0,15).
  - Pemeriksaan: versi terkoreksi tren (like dibanding median 21 post sekitarnya) berkorelasi 0,98 dengan versi biasa; efek tetap ada di dalam generasi; varian "dibanding teman seangkatan" lebih lemah untuk keluarga X (tanpa kontrol senior), jadi dipakai versi mentah.
  - Uji seed (20261115 vs 777): jumlah per zona sama persis, selisih maksimum 0,9 poin per member.
