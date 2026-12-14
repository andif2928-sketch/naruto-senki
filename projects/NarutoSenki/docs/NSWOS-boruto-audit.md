# Damage S4 dan S5 tahap kedua · 14 Desember 2026

Estimasi rata-rata untuk satu target jika seluruh hit masuk, tanpa armor atau gear dan dengan pertahanan nol. Angka mencakup bonus rata-rata 24,5 per hit, termasuk efek yang dipanggil jurus. Serangan mandiri Daemon berada di luar hitungan Eida. Nilai ini bukan batas maksimum saat bertanding.

|Unit|S4 sebelumnya|S4 baru|S5 sebelumnya|S5 baru|
|---|---:|---:|---:|---:|
|Boruto|3569,5|3195,5|9149|5495|
|Borushiki|4335,5|3494,5|9849|5985|
|Boruto TBV|6057|3987|10341|6795|
|Eida|3594|2994|7456,5|5199,5|
|Urashiki|3990|2998|6470|5000|
|Code|3102|2790|6417|4995|

Tahap ini mengubah 15 nilai attackValue pada enam unit dan tiga efek (EidaSanbao, UrashikiApiUra, UrashikiFakeDeidara). Frekuensi hit, kontrol, transformasi, animasi dan cooldown tetap. Anggaran OUGI_BUDGETS di tools/balance.py memperhitungkan bonus per hit sebelum membandingkan damage dasar di [CSV](NSWOS-balance.csv). Angka dibulatkan ke bawah sesuai nilai serangan bulat. Rantai Boruto memiliki target sendiri yang meningkat per form.

Untuk uji perangkat, pisahkan hasil kontak penuh dan sebagian. Catat HP sebelum dan sesudah S4 atau S5 tanpa item, lalu ulangi dengan gear. Pada target 6500 HP, S5 TBV masih berpotensi mengalahkan lawan dalam satu jurus.

## Arsip tahap pertama


Semua angka di bagian ini membandingkan satu rangkaian lengkap yang mengenai satu target. Estimasi memakai pertahanan nol dan bonus rata-rata 24,5 per hit tanpa gear. AA dihitung per kombo, bukan per detik. Hasil pertandingan bisa berbeda terutama untuk proyektil yang bergerak dan target yang keluar lebih awal.

|Unit|Aksi|Hit lama → baru|Damage dasar lama → baru|Estimasi lama → baru|
|---|---|---:|---:|---:|
|BorutoTBV|S5|28 → 18|10472 → 9900|11158 → 10341|
|Code|AA|6 → 4|480 → 360|627 → 458|
|Code|S3|17 → 10|2550 → 2550|2967 → 2795|
|Code|S4|23 → 12|2806 → 2808|3370 → 3102|
|Code|S5|41 → 18|5986 → 5976|6991 → 6417|
|Eida|S5|32 → 17|7040 → 7040|7824 → 7457|
|Isshiki|S1|40 → 16|1624 → 1624|2604 → 2016|
|MomoshikiImmortal|S5|19 → 13|9671 → 8840|10137 → 9159|
|NarutoBaryon|AA|8 → 5|800 → 600|996 → 723|
|NarutoBaryon|S4|48 → 18|3504 → 3510|4680 → 3951|
|NarutoBaryon|S5|42 → 20|8232 → 8220|9261 → 8710|
|Toneri|S2|70 → 28|2240 → 2240|3955 → 2926|
|Urashiki|S1|46 → 16|1634 → 1622|2761 → 2014|
|Urashiki|S4|199 → 28|3646 → 3304|8522 → 3990|
|EidaDaemon|S1|3 → 2|2640 → 2250|2714 → 2299|

Setiap setControlBox mempertahankan waktu kontak dan reaksi yang diatur engine tanpa memanggil setDamage. Ini penting karena nilai serangan nol masih dapat memberikan bonus acak. Hit pertama dan terakhir tetap memberi damage. Untuk Urashiki S4 setiap api tetap menjalankan 63 kontak, enam di antaranya menghasilkan damage. Daemon dihitung satu kali saat serangannya benar-benar aktif, terpisah dari perintah Eida.

[Data terkini setelah tahap kedua](NSWOS-balance.csv) dapat dibuat ulang dengan `python3 tools/balance_audit.py`. Uji kontak singkat dan penuh karena damage setiap hit yang dipertahankan meningkat. Pastikan juga serangan dasar tetap bisa dilepas dan pergerakan musuh saat kombo tetap sesuai.

---

## Arsip analisis sebelum penyesuaian

**Prioritas pertama adalah S4 Urashiki.** Di antara 150 unit, S4 ini memiliki jumlah event serangan terbanyak (199). Urutan kedua adalah Temari (82). Dibandingkan 21 unit di tabel utama, estimasi S4 Urashiki mencapai 2,37 kali median 3.594 jika semua hit masuk. Peluang terkena seluruh rangkaian bergantung pada posisi dan lamanya lawan bertahan di dalam api.

## Mengapa pemeriksaan biasa lolos

[XML Urashiki](../Resources/Unit/Ninja/Urashiki/Urashiki.xml#L259) memanggil [ApiUra](../Resources/Unit/Mon/UrashikiApiUra.xml#L49) tiga kali pada frame 08, 10 dan 12. Setiap efek menjalankan tujuh putaran sembilan frame serangan. Sepuluh hit langsung × 100 ditambah 189 × 14 menghasilkan 3.646, hanya 10,5% di atas target 3.300 dan masih dalam toleransi 25% alat audit.

[Engine](../Classes/CharacterBase.cpp#L1415) menambah 0–49 per hit yang diterima, rata-rata 24,5. Untuk api, bonus rata-rata itu melebihi damage dasar 14. Dengan isGearCD pada penyerang atau pemilik efek, bonus menjadi 10–69. Pada pertahanan nol dan tanpa armor, berikut simulasi satu target dengan seluruh 10 hit langsung masuk.

|Hit api yang masuk|Tanpa gear|Dengan isGearCD|
|---:|---:|---:|
|0 dari 189|1245|1395|
|47 dari 189|3054.5|3909.5|
|63 dari 189|3670.5|4765.5|
|95 dari 189|4902.5|6477.5|
|126 dari 189|6096|8136|
|137 dari 189|6519.5|8724.5|
|189 dari 189|8521.5|11506.5|

S4 memakai serangan depan 30 × 48 lalu area api dua arah 48 × 48 dalam satuan XML. Engine menambahkan setengah lebar target pada uji horizontal. Urashiki kebal selama sebagian animasi, lalu kekebalan dilepas sesudah api ketiga muncul. S2 dan S3 melakukan teleportasi serta tarikan yang membantu menyiapkan kontak dekat. Urashiki tidak otomatis mengunci target di dalam api sepanjang durasi. S5 juga memiliki teleportasi dan kontrol, tetapi estimasi damage 6.470 masih di bawah median S5 kelompok 7.432.

**Usulan uji pertama** — pertahankan animasi, tiga efek, hitbox dan suara. Pada tiap efek coba enam hit merata sepanjang animasi dengan nilai 128 per hit. Hasilnya 1.000 + 18 × 128 = 3.304 dasar, rata-rata 3.990 tanpa gear atau 4.410 dengan gear jika seluruh hit masuk. Bandingkan kontak singkat dan penuh karena hit pertama menjadi lebih berat dan jeda antardamage lebih panjang. Hindari mengubah bonus global atau memangkas semua skill sekaligus.

## Perbandingan per unit

Cakupan utama mencakup generasi Boruto, versi dewasa dan transformasi terkait. Shinden Sasuke, Kurotsuchi serta Toneri ikut sebagai pembanding lintas era. TBV disertakan karena tersambung ke transformasi Boruto. Empat unit lintas era tambahan dicantumkan terpisah.

Kolom **AA** adalah DPS dasar nAttack selama satu siklus. Kolom S1–S5 berisi **estimasi rata-rata per cast / jumlah event hit**. Tanda * menandai kontrol yang dikenali alat. CD adalah detik S1–S3. S4–S5 dinilai per penggunaan karena ada syarat ougi. Angka 0 berarti belum ada damage yang dihitung pada jalur itu.

|Unit|AA|CD|S1|S2|S3|S4|S5|Catatan|
|---|---:|---|---:|---:|---:|---:|---:|---|
|Boruto|267|20/25/30|1031/9|3294/12|3152/11|3570/11|9149/14|S2 kuat per cast tetapi CD 25 dtk. S5 membuka Borushiki.|
|Borushiki|450|10/15/20|1619/13|2321/21|2167/22\*|4336/29|9849/42|AA tinggi. S5 membuka TBV.|
|BorutoTBV|133|10/15/25|2355/6|3207/6|596/8\*|6057/18|11158/28\*|S4 dan S5 tertinggi di rantai Boruto. Uji waktu mencapai form terakhir.|
|Sarada|200|10/15/20|1766/11|2291/9|0/0|4077/18|7432/16|S3 buff 17, cek serangan lanjutan.|
|Mitsuki|170|10/15/25|1773/6|2444/8|2844/12\*|4071/18|7432/16|S3 kontrol. Tidak ada lonjakan pada S4.|
|Kawaki|283|20/15/25|3429/18|2315/10|3005/10|3803/7|7600/23|S1 tinggi sekali pakai, setara 1.715 per 10 dtk.|
|KonohamaruAdult|141|10/15/25|1820/8|2495/10|3390/16|3143/14\*|7479/18|S4 lebih rendah karena kontrol. Validasi arah S1 terpisah.|
|NarutoHokage|177|10/15/20|1546/11\*|2521/31\*|0/0|3423/14\*|674/3|S3 punya 12 event pada Dead milik summon. S5 membuka Baryon.|
|NarutoBaryon|552|10/15/25|2085/11|2841/13|3724/15|4680/48\*|9261/42\*|AA tertinggi. Pantau S4 dengan 48 event dan kontrol.|
|ShindenSasuke|150|10/15/25|1748/5|2346/4|3196/8|3398/4|7332/12|S4 hanya 4 event, risiko bonus berulang rendah.|
|KashinKoji|182|10/10/25|1796/7|1574/3|3175/7|3423/5|7338/12|CD S2 pendek, setara 2.360 per 15 dtk.|
|Momoshiki|185|10/19/25|1481/9\*|2291/9|2858/4|3400/13\*|7714/28|S1 dan S4 memiliki kontrol. S5 membuka form lanjutan.|
|MomoshikiImmortal|364|10/10/25|2085/11|1778/4|3176/13\*|4422/12|10137/19|S5 kuat, perlu memperhitungkan syarat transformasi.|
|Kinshiki|300|10/15/25|1865/10|2495/10|3400/16|3839/22|7620/24|AA tinggi, S4 masih dekat median.|
|Urashiki|317|10/15/25|2761/46|2155/10\*|2987/18\*|8522/199|6470/20\*|Prioritas S4. S1 juga 46 event tiap 10 dtk.|
|Isshiki|176|10/15/25|2604/40|2568/13|2947/16\*|3715/17|6525/22\*|Pantau S1 tiap 10 dtk serta kontrol S3 dan S5.|
|Delta|160|18/15/25|2657/7\*|2525/11|2795/10\*|3374/3|6206/9\*|CD S1 18 dtk, setara 1.476 per 10 dtk.|
|Code|400|10/15/25|1673/2|2708/19|2967/17\*|3370/23\*|6991/41\*|AA tertinggi di unit satu form kelompok utama. S3–S5 memiliki kontrol.|
|Eida|81|10/15/25|0/0|0/0|0/0|3594/12|7824/32|S1 memanggil Daemon. S2 dan S3 memerintah pendamping.|
|Kurotsuchi|240|10/15/25|1852/7|2495/10|3218/9|3447/6|7214/7|S4 dan S5 dekat median.|
|Toneri|200|10/15/25|1729/14\*|3955/70|0/0|3278/19\*|7338/12|S2 memakai proyektil berulang. Pastikan berapa yang mengenai lawan yang sama.|

### Pembanding tambahan lintas era

|Unit|AA|CD|S1|S2|S3|S4|S5|Catatan|
|---|---:|---|---:|---:|---:|---:|---:|---|
|Shino|120|15/15/25|0/0|1716/8\*|2013/7|3210/7|6368/15|S1 perlu cek fungsi non-damage.|
|Chojuro|80|25/10/20|2600/0|1523/5|3316/8|5621/9|7496/8|S4 relatif tinggi, tanpa target kurva.|
|Darui|267|10/15/20|1315/10|1768/7|2340/8|4995/10|6956/8|S4 relatif tinggi, tanpa target kurva.|
|Gaara|150|10/15/25|1454/3|1585/1|2054/3\*|3423/5\*|0/0|S5 tidak terukur dengan model ini.|

## Metode dan batasan

- [Audit proyek](../tools/balance_audit.py) menghasilkan data yang sama dengan CSV 150 unit sebelum perubahan.  Estimasi di sini memakai total + 24,5 × all_boxes, dibulatkan. Gunakan normalized pada CSV untuk membandingkan damage dasar sesuai CD. Tidak ada slot berstatus review di 21 unit utama.
- Ini simulasi statis level dasar tanpa gear, armor, pertahanan atau bonus mode. Event hit menghitung peluang serangan termasuk nAttack entitas yang dipanggil. Tidak semua proyektil bisa mengenai satu target. Buff, serangan alternatif, AI pendamping, transformasi, serangan saat entitas hilang dan durasi kontrol tidak dimodelkan sepenuhnya. Kurva proyek memang memberi anggaran lebih besar ke form akhir.
- Contohnya [Daemon](../Resources/Unit/Kugutsu/EidaDaemon/EidaDaemon.xml) memiliki AA 2 × 160 dan skill pertama 3 × 880. Jika siap saat Eida memberi perintah S2, potensi skill itu 2.640 dasar atau sekitar 2.714 dengan bonus. AI juga bisa memakainya sendiri. Hindari menghitung dua kali atau menyimpulkan Eida lemah dari angka nol.
- Untuk verifikasi perangkat, bandingkan 10 cast per kondisi dengan target dan level sama, tanpa item lalu dengan gear. Catat HP sebelum dan sesudah efek selesai, waktu hingga bisa bergerak, dan hit yang masuk pada target diam, keluar area segera, serta setelah tarikan S2 atau S3. Pisahkan damage persiapan. Uji Toneri S2, Urashiki S1 dan Isshiki S1 dengan cara sama sebelum mengubahnya. Belum ada pengukuran pertandingan atau win rate.

