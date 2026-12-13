# NSWOS — 12 Desember 2026, tahap kedua

## Roster dan pemulihan

Ada 117 karakter di lima halaman. Baris pertama halaman 3 mengikuti urutan bijū dari Gaara sampai Killer Bee. Tiga posisi terakhir di halaman 5 memakai `None`, tidak dapat dipilih dan tidak masuk daftar acak online maupun offline.

Arsip `NARSEN/archive/removed-heroes-2026-12-12-batch2/` di luar repo menyimpan 305 file untuk MetalLee, SumireKakei, Deepa, Code, Eida dan Mangetsu beserta summon terkait. Periksa `SHA256SUMS` dari direktori arsip. Gunakan `before/` sebagai pembanding untuk memulihkan registrasi secara selektif. Arsip tahap pertama tetap terpisah.

## Audio dan mekanisme yang perlu diuji di perangkat

- Pain dan Suigetsu memakai satu klip masing-masing dari `Resources/Audio/Intro/Pain.ogg` dan `Suigetsu.ogg`. Folder `v1.27_beta4_sliced` hanya memuat gambar dan laporan. Raikage3 memakai `Ay.ogg`. Coba di seleksi lokal dan online, termasuk berpindah karakter sebelum jeda suara 0,2 detik habis.
- ImmortalSasuke S3 mengembalikan basic berikutnya ke normal begitu serangan diperkuat mulai berjalan. Satu ketukan tetap menyelesaikan rangkaian enam hit. Uji serangan meleset, menahan tombol dan berpindah arah. Basic kedua harus normal.
- Naruto Sage S3 memakai batas depan 60 piksel dari sebelumnya 52, dibatasi panjang sprite tiap frame. Periksa kedua arah dan serangan belakang. S1 dan S4 tidak berubah.
- Fugaku memakai ScreenBackdrop. Hujan Pain, kabut Juzo dan transisi Hizashi memakai jalur lama dengan pemeriksaan kepemilikan. Bandingkan saat memakai karakter sendiri, melawan COM dan bermain online. Damage dan suara tetap berjalan.

## Sumber portrait

Pose baru Isshiki, KonohamaruAdult dan Danzo berasal dari PNG transparan lokal `ninja_pixel_4_exclusive_extracted/Standalone_PNG`. Lihat `POSES` di `tools/nswos_heroes.py`. Danzo memakai pose ini juga untuk diamond. Borushiki mempertahankan tanda Karma dan tanduk dari artwork awal dengan framing baru. Akatsuchi memakai sumber lama dengan xBR. KinkakuGinkaku memakai sumber lama, dengan komposisi CutIn yang mempertahankan kipas. Tiga karakter terakhir masih memerlukan sumber HD alternatif.

Referensi yang ditemukan di web untuk evaluasi selanjutnya. Tautan ini tidak dibundel sebagai aset game.

- [Kinkaku dan Ginkaku — DeviantArt](https://www.deviantart.com/dp1757/art/%5BNEW%5D-Ginkaku-and-Kinkaku-%7C-Naruto-Blazing-Render-839692149)
- [Akatsuchi — Pinterest](https://www.pinterest.com/pin/akatsuchi-by-deidara465-on-deviantart--377458012502719707/)
- [Borushiki — DeviantArt](https://www.deviantart.com/blaker115/art/Borushiki-955795988) dan [referensi Karma — Pinterest](https://www.pinterest.com/pin/kurahiidenn-on-twitter-borushiki-colored-borutoch54-hope-you-like-it-borushiki-boruto-nar--587860557627855488/)
- [Konohamaru dewasa — DeviantArt](https://www.deviantart.com/maxiuchiha22/art/Adult-Konohamaru-render-3-%5BNxB-Ninja-Tribes%5D-838307870)
- [Isshiki — Pinterest](https://ph.pinterest.com/pin/isshiki-otsutsuki-render-full-body-by-uchihaclanancestor-on-deviantart--372321094202881447/)
- [Danzo — DeviantArt](https://www.deviantart.com/itxchis/art/Danzo-Shimura-%5BBattling-With-Your-Eyes%21%5D-888431744)

## Ikon Boruto

Dua sheet ChatGPT dari Project Narsen melalui ego-browser dibuat dengan referensi sprite per slot dan ikon NSWOS. Untuk membangun ulang dari direktori project gunakan perintah berikut.

```sh
for hero in Borushiki BorutoTBV
do
  python3 tools/make_skill_icons.py "$hero" "../../../raw_assets/branding/skill_icons/${hero}_icons_raw.png" --slots 1,2,3,4,5 --padding 0.15
done
```
