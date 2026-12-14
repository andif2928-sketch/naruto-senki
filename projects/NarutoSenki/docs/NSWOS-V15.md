# Roster V15 · 13 Desember 2026

Kelima halaman terisi penuh dengan 120 karakter. Code dan Eida berada di samping Delta pada halaman 5. Baris Jinchuriki tetap di awal halaman ketiga. Mangetsu kembali dengan kit V15 dan berdampingan dengan kelompok Kiri. Kurotsuchi berada di sebelah Akatsuchi, Shibi di kelompok Konoha dan Indra di sebelah Ashura.

## Skin dan arsip

| Kartu | Pilihan SKIN | ID unit |
|---|---|---|
| Pain Tendo | Ronin Samurai | PainRoninSamurai |
| Tobirama | Ronin Samurai | TobiramaRoninSamurai |
| Nagato | Kid | NagatoKid |
| Obito War Mask | Tobi Extermination | TobiExtermination |

Setiap skin tetap memakai sprite, skill dan suaranya sendiri. Nagato Kid tetap memakai empat skill. Identitas induk dipakai untuk catatan hasil dan mencegah pilihan ganda online. Obito Rikudou tetap memiliki kartu dan jalur transformasi sendiri.

Arsip HimawariTBV dan UzumakiAshina berada di `NARSEN/archive/removed-heroes-2026-12-13-v15/`, di luar repo game. Periksa 91 file dengan `shasum -a 256 -c SHA256SUMS` dari folder arsip. Direktori `before/` menyimpan referensi registrasi sebelum penghapusan. Pulihkan entri terkait saja jika diperlukan. Versi Mangetsu lama tetap ada di arsip 12 Desember tahap kedua.

## Impor

Gunakan salinan kerja dari `~/Downloads/1/Sprite Character V15`. Pertahankan folder sumber. Perintah berikut memakai variabel `T` untuk direktori kerja berisi keempat paket yang sudah disiapkan.

- Tempatkan klip intro dan ougi Shibi serta Indra dalam Audio/Intro dan Audio/Ougis menurut nama slot asal. Untuk Kurotsuchi gunakan Shikamaru.wav sebagai intro dan Ougiskurotsuchi.ogg sebagai Shikamaru_ougis.ogg. Mangetsu memakai klip S5 paket dan suara CutIn bersama karena paket tidak menyertakan klip ougi terpisah.
- Pada Mangetsu ganti awalan audio orochimaru_ menjadi Mangetsu_ beserta referensi XML. Prioritaskan atlas Skill agar enam frame pembuka gulungan tidak mengambil potongan tubuh dari atlas utama.
- Untuk mereproduksi Indra gunakan SasukeRinnegan dari revisi `dc77f32c` sebagai graft. Sejak 13 Desember 2026 S5 Sasuke sudah diganti dan Indra mempertahankan animasi lamanya. Di XML graft ganti mon SasukeRinneganSakuraBom menjadi ArrowImpact dan klip sasuje_0_95.ogg menjadi Audio/Tsunade/Indra_Skill05.wav. Sertakan efek nnj_5_32, nnj_1_20 dan nnj_5_39 di folder Audio/SasukeRinnegan paket kerja. Berikan salinan Mon dengan nama ArrowImpact dan atlas pendukung dengan frame ArrowImpact_024 sampai 034. Pertahankan behaviour SakuraBom. Hapus pemanggilan peluru Baam yang hanya menampilkan latar putih.
- Perintah ini digunakan untuk impor awal. Untuk mengulang pada unit yang sudah terpasang tambahkan `--replace` setelah uji `--dry-run`. Simpan penyesuaian pascaimpor sebelum menimpa unit.

```sh
./tools/narsen import "$T/Otsutsuki Indra" --unit Element/Tsunade/Tsunade.xml=Indra --max-actions Indra:13 --slot-map Indra:skill05=@SasukeRinnegan:skill05 --graft-from SasukeRinnegan="$T/graft"
./tools/narsen import "$T/Kurotsuchi" --unit Assets/Element/Shikamaru/Shikamaru.xml=Kurotsuchi --max-actions Kurotsuchi:13
./tools/narsen import "$T/Mangetsu Hozuki" --unit Orochimaru.xml=Mangetsu --max-actions Mangetsu:13 --prefer-sheet Mangetsu=Skill
./tools/narsen import "$T/Shibi Aburame" --unit Hinata/Hinata.xml=Shibi --max-actions Shibi:13
```

Saat mengimpor ulang S5 Indra, periksa juga piksel pada `Indra_G05_Skill05_018` hingga `020`. Sprite sumber memuat Sasuke di balik Susanoo. Ketiga frame ini sekarang menampilkan pose `Indra_Idle_01` pada koordinat kaki yang sama dengan frame berikutnya. Setelah Susanoo menghilang, pakai urutan idle 01 → 02 → 01 tanpa gerakan tangan S3. Pertahankan waktu sembilan hit dan lima hit ArrowImpact. Jalankan tes siluet di `test_v15_roster.py`.

S2 Indra memakai jeda 5 saat segel. Kurotsuchi memakai satu CutIn S5, damage S1/S3 aktif dan S5 sebesar 1006 per hit. Hapus addHP saat berjalan. Pastikan idle Shibi bebas dari addHP dan setCounter. Cooldown S1–S5 adalah 10, 15, 25, 1, 1. Jalankan balance.py --fit, ai_profile.py dan compress_hero_audio.py --manifest, lalu uji regresi test_v15_roster.py.

## Visual dan kredit

Indra memakai HeroHalf NSWOS 1.0.2. Mangetsu memakai potret proyek sebelumnya. Shibi dan Kurotsuchi menggunakan potret baru dengan persetujuan pengguna, berdasarkan sprite V15, [referensi Shibi](https://gen.jut.su/uploads/heroes/1353324501_shibi-aburame.jpg) dan [referensi kostum Tsuchikage oleh iEnniDESIGN](https://www.deviantart.com/iennidesign/art/Boruto-The-Next-Generation-Kurotsuchi-Tsuchikage-594448501). Sumber di `raw_assets/branding/heroes/`. Ikon dibuat melalui ChatGPT di Project Narsen. Sheet di `raw_assets/branding/skill_icons/` diproses dengan make_skill_icons.py --padding 0.12. Kredit paket Kurotsuchi ada di Credits.txt (Bazooka Nori dan F.Mitsuki), Mangetsu di Credito.txt ([SLG] Senki Channel).

## Ninja Pixel 4 Exclusive

Kinshiki berada di sebelah Momoshiki pada halaman 5. Kakashi Kid dan Obito Kid berada di samping Rin pada baris Team Minato. Fugaku pindah ke kelompok Konoha di halaman 4.

Sumber unit ada di `raw_assets/ninja_pixel_4_exclusive_extracted/_raw_assets`. Siapkan paket kerja terpisah untuk setiap hero di `$T` dengan struktur Unit/Ninja, Unit/Mon dan Audio. Gunakan 13 aksi pertama karena aksi ekstra tidak dipakai dan beberapa referensi di luar S5 hilang. Frame unik hingga S5 termasuk summon berjumlah 119 untuk Kinshiki, 124 untuk ObitoKid dan 110 untuk KakashiKid.

```sh
for h in Kinshiki ObitoKid KakashiKid; do
    ./tools/narsen import "$T/$h" --unit "Unit/Ninja/$h/$h.xml=$h" --max-actions "$h:13"
done
```

- Character Select mengacak empat intro Jepang per hero dari MP3 ResourceMuseum yang diberikan pengguna. Catatan potongan ada di `raw_assets/voice_library/Voice-JP.md`. File datar untuk cadangan berisi intro pertama. Ketiga unit tidak memiliki transformasi.
- Kinshiki memakai dialog pengakuan terhadap lawan ketika kalah dan efek umum `Audio/Effect/combo2.ogg` pada S5. Paket tidak menyediakan suara ougi terpisah untuk Kinshiki.
- Obito Kid dan Kakashi Kid mempertahankan suara kalah Ninja Pixel. Kakashi Kid memakai Hurt dari Kakashi dewasa serta efek dash dan thunder_effect untuk mengganti effect_sound22 dan effect_sound35.
- Dogs2 dan Paku2 pada S1 serta Raiju pada S5 menggunakan behaviour Effect untuk menjalankan nAttack sekali hingga setDetonation. Delay negatif Paku2 diganti satu frame. Ketiga hero menggunakan profil one_form di balance.py.
- Potret memakai gambar *_ninja4.png dari paket. Ikon dibuat lewat ChatGPT di Project Narsen memakai referensi frame dan gaya NSWOS, kemudian diproses dengan make_skill_icons.py --padding 0.12.

## Pembaruan seleksi dan Mecha Naruto

MechaNaruto berada di halaman 2 slot 16 sebagai karakter mandiri. Kelas, empat atlas, XML 13 aksi, suara battle, ikon dan CutIn berasal dari versi proyek sebelum commit `2d4179f4`. Pertahankan batas jangkauan di `Classes/Core/Shinobi/MechaNaruto.hpp`. Tobirama Ronin Samurai tetap skin Tobirama.

Untuk MechaNaruto, Jugo, Rasa dan Raikage3, Character Select memakai empat klip Jepang per hero dari MP3 pengguna. Sumber, waktu potong dan SHA-256 ada di `NARSEN/raw_assets/voice_library/<Hero>/manifest.json`. File datar adalah cadangan intro pertama. Jangan pulihkan empat suara Jugo versi lama karena berisi dialog Yugito. Kurotsuchi sengaja tanpa intro. Akatsuchi dan UzumakiMito menunggu rekaman yang sesuai.

Atur framing seleksi di `previewFit` dalam `lua/ui/NswosSelect.lua` dan framing detail di `detailFit` dalam `lua/ui/SkillLayer.lua`. Posisi horizontal COM dicerminkan. Penyesuaian ini tidak mengubah gambar layar hasil.

## Paket Kakashi dan Hiruko

Sumber Kakashi adalah folder `Kakashi By Dede Rustandi` dan Hiruko memakai `HirukoNewSound`. Siapkan salinan kerja di `$T`, perbaiki kapitalisasi audio dan nama efek sesuai pemilik. Kedua paket tidak menyertakan intro khusus. Gunakan suara Kakashi dari `Kakashi1_skill4.ogg` dan Hiruko dari `Hiruko_Skill02.wav` untuk Character Select. Keluarkan efek kabut merah hitam `DeidaraBom` dari paket Hiruko dan referensi frame kabut dari PetirViral. Jangan mengganti kabut dengan frame kosong atau delay.

```bash
./tools/narsen import "$T/Kakashi" --unit Jugo/Jugo.xml=Kakashi --replace --max-actions Kakashi:13 --stats-from Kakashi:Kakashi
./tools/narsen import "$T/Hiruko" --unit Pain/Pain.xml=Hiruko --replace --max-actions Hiruko:13 --stats-from Hiruko:Hiruko
```

Kedua karakter memakai GenericShinobi dengan 13 aksi. Periksa kembali damage dan cooldown setelah impor. Sheet ikon ada di `raw_assets/branding/skill_icons/`. Gunakan `make_skill_icons.py` dengan `--padding 0.12`. Arsip audio sebelum penyesuaian volume dan aset yang diganti ada di `NARSEN/archive/nswos-2026-12-13-kit/`.

## Idle Pakura

`Pakura_Hover_0` hingga `Pakura_Hover_6` di `Pakura_3.plist` berbagi satu pose mengambang dengan kedua tangan terbuka. Offset mengatur gerak naik turun. `Pakura_Idle_01` hingga `04` dengan bola api tetap dipakai oleh stance S3. Simpan pose idle terpisah dari `Pakura_Skill02_16` yang mengulurkan tangan ke depan. Sumber pose dan cadangan atlas sebelum koreksi tersimpan di `NARSEN/archive/nswos-2026-12-13-kit/poses/`.

## Paket tanggal 14 Desember 2026

Hanzo memakai paket `Hanzo Salamander ` (slot Tsunade), Momoshiki memakai slot Gaara, dan Shino memakai slot Shino. Cadangan sebelum penggantian, skrip persiapan, perintah impor dan aset lama yang tidak terpakai ada di `NARSEN/archive/nswos-2026-12-14-hms/`. Ikuti petunjuk di README.md dalam arsip untuk menjalankan simulasi impor dan memperbarui manifest.

- Hanzo tetap menggunakan intro, suara terluka dan suara mati lama. Paket tidak menyediakan klip pengganti khusus Hanzo untuk ketiganya. H5 berasal dari folder audio karakter. Salamander, klon, bom dan kabut memakai nama milik Hanzo. Damage utama S4 dan S5 berasal dari karakter.
- Momoshiki tetap bertransformasi ke MomoshikiImmortal setelah S5. Referensi S4 ke `04_05.mp3` dihilangkan karena paket hanya berisi empat klip S4.
- Shino memerlukan 18 aksi. S1 mengganti serangan biasa dengan skill10. Empat hit BugBone diputar sebelum detonation karena engine langsung menghapus entitas saat detonation. Seleksi memakai intro tunggal dari paket.
- KonohamaruAdult memakai satu potret `hero/slain` untuk Has Slain dan Training Inspector. Rasengan S1 memakai serangan frontal dan jangkauan sesuai bagian frame yang tergambar.

### Ikon dan posisi kaki kit 14 Desember

Sheet ChatGPT di `raw_assets/branding/skill_icons/{Hero}_icons_raw.png` memakai referensi Naruto dan frame puncak tiap jurus. Jalankan `tools/make_skill_icons.py` dengan `--slots 1,2,3,4,5 --padding 0.12`. Cadangan ikon lama dan pratinjau perbandingan ada di `NARSEN/archive/nswos-2026-12-14-hms-icons/`.

| Kit | S1 | S2 | S3 | S4 | S5 |
|---|---|---|---|---|---|
| Hanzo | Sabit berantai | Kabut racun | Terjangan ungu | Gelombang ungu | Salamander |
| Momoshiki | Petir biru | Tebasan api | Semburan api | Pukulan golem lava | Bola energi merah |
| Shino | Penguatan serangga | Kawanan udara | Serangga dari tanah | Pusaran serangga | Bola serangga |

Saat impor ulang, periksa garis tanah dengan `tools/frame_truepos.py`. Koreksi vertikal −1 px dari hasil impor pada Hanzo NAttack 15–24, Momoshiki NAttack 08–14, S1 20–30, S4 15–30, S5 11–16 dan 19–28, serta Shino S5 01, 02 dan 04. Gunakan telapak kaki sebagai acuan. Rantai Hanzo dan efek tanah bisa melewati garis tersebut. Pertahankan fase melayang Momoshiki S3 dan S5. Tes `test_kit_grounding.py` juga memeriksa skill10 Shino setelah buff S1.

## 14 Desember 2026 · Gaara dan Sasuke Hebi

120 slot dan 151 unit. Pilih ImmortalSasuke lalu HEBI di menu skin. Hebi memiliki lima jurus sendiri tanpa transformasi. Sasuke default tetap menuju SasukeRinnegan. Potret Hebi memakai bd16c2378dfb46c4daee4ab7a3d1affc.png dari pengguna. Sumber terdaftar di raw_assets/branding/heroes/SasukeHebi.png. Sumber ikon kedua kit berada di raw_assets/branding/skill_icons.

Gaara memakai atlas dan XML asli Gaara3 dari paket yang sama dengan 257 gambar hasil slicing. S2 memakai GaaraSandPillar (10 hit damage dari 27 kontak). Intro memakai Kata² 3.ogg dan ougi memakai Gaara3 Skill 05-01.ogg. Empat referensi audio Gaara memakai nama berkas tanpa angka 3. Efek Qilin7 saat mati dan SandSRK di luar lima slot tidak dipakai.

Hebi tidak memakai regen, counter idle, efek saat knockdown, atau lapisan hujan S4 dari paket. Referensi suara xx, Sasuke_0-48.wav dan Sasuke_0-53.wav tidak tersedia dan dihapus. Kirin tetap ada di atlas utama.

Arsip di luar repo berada di NARSEN/archive/nswos-hebi-gaara-2026-12-14. Folder ini memuat kit lama Gaara, skrip staging dan atlas tambahan Hebi. Untuk mereproduksi dari kondisi sebelum impor, jalankan dari projects/NarutoSenki dengan R menunjuk root NARSEN. Uji masing-masing perintah import dengan --dry-run terlebih dahulu.

```sh
B="$R/archive/nswos-hebi-gaara-2026-12-14"
export G="$R/raw_assets/ninja_pixel_4_exclusive_extracted" S="$HOME/Downloads/Sasule Hebi"
PYTHONPATH=tools python3 "$B/prep.py"
./tools/narsen import "$B/g" --unit Gaara3/Gaara3.xml=Gaara --replace --max-actions Gaara:13 --stats-from Gaara:Gaara
./tools/narsen import "$B/s" --unit Sasuke/Sasuke.xml=SasukeHebi --max-actions SasukeHebi:13
```

Arsipkan empat Mon lama milik Gaara dan audio yang tidak dipakai sebelum memperbarui manifest audio, profil AI dan CSV balance.

### Kalibrasi hit Hiruko dan Hebi

- Hiruko memakai 12 batas jangkauan NAttack di Hiruko.hpp sesuai ujung efek pada frame kontak. Pertahankan offset kaki di atlas. S1, S3, S4 dan S5 memasang invincibility sebelum frame pertama dan melepasnya sesudah frame terakhir.
- Hebi memakai enam kontak NAttack pada frame 2, 9, 17, 29, 35 dan 42. Toleransi jalur menjadi 40 px. Untuk S2, frame 1–7 dicerminkan dan offset X ditambah 16 px. Frame 8–19 bergeser 20 px ke kiri dan turun 30 px. Gerak mundur pada frame 20 menjadi 24 px. Hanya serangan api terakhir yang memakai jangkauan jauh.
- Setelah impor ulang, terapkan kembali kalibrasi XML dan plist ini. Jalankan test_hiruko_hebi_contacts.py dan perbarui AiProfiles.h.

### Hiruko · tarikan air dan airborne S1

- NAttack menarik maksimal 24 px per kontak air, termasuk saat target belum mendarat dari akhir kombo sebelumnya. S2 menarik maksimal 56 px per kontak. Keduanya berhenti menarik secara horizontal pada jarak 36 px dan mengoreksi jalur hingga 10 px tanpa melewati posisi caster.
- S2 memakai jangkauan tiap frame di Hiruko.hpp. Frame 3–5 dan 8–9 menarik, lalu 10–11 melontarkan. Delapan hit tetap bernilai 239 per hit sebelum bonus.
- S1 melontarkan setiap target sekali pada kontak pertama yang memenuhi syarat. HirukoLightningClone dan HirukoPetirViral berbagi daftar target per cast di CharacterBase.cpp. Pertahankan a_hit di XML kedua Mon karena HirukoPetirViral juga digunakan oleh S4.

### Hiruko S1 dan intro Indra · 14 Desember 2026

HirukoLightningClone menampilkan frame S1 04–14. Frame 15–18 memakai posisi Hiruko langsung, menggantikan empat frame kosong terakhir. Offset atlas berubah −210 px pada X dan +2 px pada Y agar telapak kaki tetap pada Y = 0 saat kembali ke idle. Lindungi posisi ini dengan test_hiruko_s1_returns_on_caster_ground_line.

Intro seleksi Indra memakai potongan 32,205–34,195 detik dari MP3 Indra Ots yang diberikan pengguna, dalam format Ogg Vorbis mono 44,1 kHz. Voice battle tetap memakai berkas sebelumnya.

### Hanzo S2 · asap dan bunshin

Asap memicu tiga tick racun masing-masing 100 damage dasar dalam tiga detik. Hit lanjutan selama racun aktif tidak menumpuk atau memperpanjang durasinya. Invincibility melewatkan tick. Racun terpisah dari burn dan berhenti saat korban mati atau berganti form.

Setelah asap, satu HanzoBunshin muncul. MonProvider memilih kelas HanzoBunshin sebelum fallback Effect. Bunshin mencari musuh terdekat dalam radius 360 px, mengejar dan mulai meledak pada jarak 52 px atau saat batas empat detik tercapai. Animasi ledakan memiliki empat kontak dengan jangkauan horizontal 116 px dan toleransi jalur 64 px. Potensi dasar penuh 1.874 terdiri dari asap 1.430, racun 300 dan ledakan 144.
