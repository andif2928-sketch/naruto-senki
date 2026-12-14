# Audit damage NSWOS · 14 Desember 2026

[CSV per aksi](NSWOS-balance.csv) memuat 151 unit termasuk skin dan transformasi. Untuk memperbaruinya, jalankan `python3 tools/balance_audit.py > docs/NSWOS-balance.csv` dari direktori proyek NarutoSenki.

## Penyesuaian S5 pada 14 Desember

Perkiraan saat semua hit mengenai satu target memakai bonus rata-rata 24,5 per hit. Batas 7.000 dibulatkan ke bawah per hit. Frame, frekuensi hit dan kontrol tetap sama.

| Form | Hit | Damage dasar per hit | Estimasi sebelum | Estimasi sesudah |
| --- | ---: | ---: | ---: | ---: |
| Naruto Baryon | 20 | 411 → 325 | 8.710 | 6.990 |
| Momoshiki Immortal | 13 | 680 → 513 | 9.158,5 | 6.987,5 |

## Hasil

- 103 unit mengikuti kurva proyek. Dari 514 slot aktif, 483 skill damage berada dalam batas dan 31 masuk kategori utilitas. NagatoKid hanya memiliki empat skill aktif.
- 48 unit lama menyumbang 240 slot pembanding. Angka mereka dicatat tanpa memaksakan kurva karakter baru.
- 98 dari 483 skill damage memiliki minimal 20 event serang termasuk entitas anak. Jumlah event tidak memastikan semua serangan mengenai satu target.
- Audit mengurangi damage 47 skill pada 39 unit karena efek kontrol juga terjadi lewat stun satu detik atau entitas anak. S5 Tenten dikoreksi terpisah. Tidak ada perubahan durasi stun atau cooldown pada penyesuaian ini.

| Aksi | Potensi awal | Setelah koreksi | Penyebab |
| --- | ---: | ---: | --- |
| KinkakuGinkaku S1 | 1.710 | 1.377 | Tarikan dari proyektil angin |
| Muu S4 | 3.672 | 2.808 | SandBall memanggil proyektil CC |
| NarutoRikudou S5 | 13.320 | 10.471 | Tarikan Green dan empat hit Red. Hit Red senilai 1.000 dulu tidak terhitung |
| Tenten S5 | 6.000 langsung, burn lama 1.000 per detik | 6.000 termasuk burn | 40 × 125 langsung dan 5 × 200 burn |
| Asuma S5 | 5.300 langsung, burn lama 1.000 per detik | 6.300 termasuk burn | Damage langsung dipertahankan dan timer mengikuti aturan burn bersama |

Burn memakai satu jadwal per korban. Serangan berikutnya memperbarui jumlah tick dan pemilik damage tanpa menumpuk jadwal. Asuma dan Tenten memberi lima tick. NAttack SasukeRinnegan saat buff 17 memberi tiga tick 200 setelah hit yang memenuhi syarat. Angka ini bergantung pada penggunaan stance sehingga tidak ditambahkan ke S1 pertukaran posisi. Tabel menggambarkan satu cast tanpa refresh dari serangan lain.

## Cara membaca

Angka level 1 memakai attackValue per event, serangan Mon dan proyektil termasuk rantai pemanggilan, serta estimasi clone, stance dan buff yang didukung tools/balance.py. Kolom total mencakup estimasi itu. Kolom all_boxes menghitung event XML yang terjangkau lewat nAttack entitas. S1–S3 dinormalisasi ke cooldown 10, 15 dan 25 detik. S4–S5 dibandingkan per cast. Target mengikuti jumlah form, dengan toleransi umum 25%. Target skill kontrol adalah 85% dari acuan sebelum diskon dan batas atasnya 90%. Skill utilitas tidak dipaksa memenuhi target damage.

Hasil ini tidak mensimulasikan posisi lawan, armor, pertahanan, bonus acak per hit, pembatalan kombo, benturan berulang maupun waktu CC efektif. Audit tidak menjumlahkan durasi stun setiap frame. Kolom basic_seconds memakai 10 fps dan setDelay XML. Kolom basic_dps membagi damage satu rangkaian dengan waktu animasinya, tanpa jeda antarkombo atau penggantian aksi oleh class C++.

## Prioritas uji di HP

| Basic attack | Durasi XML | Damage seluruh rangkaian | Per detik |
| --- | ---: | ---: | ---: |
| Naruto | 1,10 dtk | 300 | 273 |
| MadaraUchiha | 1,10 dtk | 900 | 818 |
| PainRoninSamurai | 11,52 dtk | 7.865 | 683 |
| NarutoKCM | 3,98 dtk | 2.460 | 618 |

Ketiga nilai tinggi ini dipertahankan. Perlu mengukur hit yang benar-benar masuk saat lawan bergerak, saat tombol dilepas dan saat lawan tertarik kembali. Uji juga Urashiki S4 dengan 199 event potensial, Kakashi S5 dengan 68 event, serta perpindahan antarledakan NarutoRikudou. Bandingkan target tanpa perlengkapan dengan target berarmor karena bonus acak dan pertahanan dihitung per hit.
