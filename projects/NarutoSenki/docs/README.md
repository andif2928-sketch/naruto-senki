# Dokumentasi NarutoSenki (NSWOS)

Tempat ini adalah pintu masuk untuk **manusia dan agent** yang akan mengembangkan project.
Aturan yang mengikat (gaya kode, larangan aset, Definition of Done) tetap ada di
`AGENTS.md` (root `NARSEN/`, di luar repo ini) — dokumen di sini menjelaskan **di mana segala sesuatu berada**
dan **bagaimana mengerjakan tugas umum** tanpa harus membaca seluruh repo lebih dulu.

## Mulai dari sini

| Kalau kamu ingin… | Baca |
| :--- | :--- |
| tahu folder mana berisi apa, dan file baru harus ditaruh di mana | [STRUCTURE.md](STRUCTURE.md) |
| menambah karakter baru (end-to-end) | [ADDING_A_CHARACTER.md](ADDING_A_CHARACTER.md) |
| mengubah / menambah aset UI, ikon skill, CutIn, audio | [ASSETS.md](ASSETS.md) |
| memahami atau menyetel AI COM / AUTO | [AI_COM.md](AI_COM.md) |
| tahu tool apa yang dipakai untuk apa | [TOOLS.md](TOOLS.md) |
| build, cek, test, pasang ke HP, rilis | [BUILD_AND_TEST.md](BUILD_AND_TEST.md) |
| menyambungkan Wi-Fi Battle (router 5 GHz, hotspot + QR, UDP) | [ONLINE_NETWORK.md](ONLINE_NETWORK.md) |

## Orientasi 5 menit

Lihat [catatan V15](NSWOS-V15.md) untuk empat kit baru, pemetaan skin, lokasi arsip, dan audit Ninja Pixel.

- **Engine:** cocos2d-x **2.2** (C++), UI/menu memakai Lua lewat tolua. Jangan memakai API cocos2d-x 3.
- **Roster:** **118 slot** aktif di **5 halaman** (`lua/class/basic.lua`, 24 per halaman, dua diamond kosong di akhir) ditambah skin & form transform; `check --all`
  memvalidasi **147 unit**.
- **Gameplay C++:** `Classes/` — layer/aktor utama di root, unit dan perilaku di `Classes/Core/`.
- **Data karakter:** `Resources/Unit/<Jenis>/<Hero>/<Hero>.xml` (hero = `Ninja/`), sprite di `*.plist` + `*.png`.
- **Tampilan:** `Resources/UI/NSWOS/**` (portret, diamond, ikon, frame) dan `lua/ui/**` (layar).
- **Aturan & kurva:** `tools/narsen_lint.py` (integritas) dan `tools/balance.py` (damage/cooldown).
- **AI:** `tools/ai_profile.py` → `Classes/Data/AiProfiles.h` → `Classes/Core/Shinobi/GenericShinobi.hpp`.

## Arsip roster V15

Backup 21 karakter dan tiga form (`SaradaAdult`, `MitsukiTBV`, `KawakiAdult`) ada di `NARSEN/archive/removed-heroes-2026-12-12/`, di luar repo kode. README di folder tersebut menjelaskan cara verifikasi dan pemulihan. Ketiga hero base tetap dapat dipilih.

## Tiga perintah yang paling sering dipakai

Semua dijalankan dari folder project (`NarutoSenki-Blacksoul/projects/NarutoSenki`):

```bash
./tools/narsen check --all          # integritas 147 unit: XML, frame, audio, registrasi, UI
python3 -m unittest discover -s tools/tests
./tools/narsen build --debug        # atau --release (wajib saat merge ke main)
```

Kontraknya: **`check --all` 0 error, unit test 0 gagal, build sukses**. Detail di
[BUILD_AND_TEST.md](BUILD_AND_TEST.md).

## Peta cepat folder

```
projects/NarutoSenki/
├── Classes/        kode C++ (game, unit, UI, online, sistem)
├── Resources/      data runtime: XML unit, sprite, audio, UI, map
├── lua/            layar & menu (Lua 5.1 / tolua, API cocos2d-x 2.2)
├── tools/          CLI narsen, linter, generator aset, importer, test
├── proj.android-studio/  project Android (APK)
├── proj.{ios,mac,win32,linux}/  project platform lain
└── docs/           dokumen ini
```

Penjelasan setiap subfolder, aturan penamaan, dan batasan loader ada di
[STRUCTURE.md](STRUCTURE.md).

**12 Desember 2026, tahap kedua.** Enam karakter MetalLee, SumireKakei, Deepa, Code, Eida dan Mangetsu beserta summon terkait disimpan di `NARSEN/archive/removed-heroes-2026-12-12-batch2/` di luar repo. Lihat README.md dan SHA256SUMS di sana sebelum memulihkan. Halaman 3 dimulai dengan delapan Jinchuriki berurutan.

[Lihat catatan tahap kedua, sumber portrait dan skenario uji perangkat](NSWOS-2026-12-12-batch2.md).

## Perbaikan setelah uji perangkat 13 Desember 2026

- `LoadLayer::perloadCharIMG` memanggil `preloadTransformChain` untuk hero yang masuk pertandingan, termasuk pergantian hero. Target mengikuti `CharacterRegistry::getTransformTarget` sampai rantai selesai atau kembali ke form yang sudah dikunjungi. Atlas, XML dan potret HUD disiapkan sebelum ultimate. Cek juga pelepasan atlas di `unloadCharIMG` ketika menambah form. Jalur ini menambah kebutuhan memori dan waktu loading awal khususnya untuk form besar seperti ObitoUnmask.
- Di Android, atlas dikemas sebagai PVR.CCZ. Pemuat PNG asinkron tidak mendekode format tersebut. Gunakan jalur plist yang sama dengan loader pertandingan. Lint membaca rantai dari registry. `PRELOAD_EXTRAS` tetap diperlukan untuk aset tambahan seperti summon.
- Uji ObitoRikudou → ObitoZetsu pada cast pertama, dua transformasi Naruto, dan perubahan bolak-balik Lee. Amati frame akhir, HP dan tombol skill. Cek juga pertandingan dengan banyak form besar. Suara KURAMA.ogg hanya diputar oleh XML S5 NarutoKuramaLink. Batas depan pukulan dan tendangan S3 NarutoSage sekarang 78 piksel.
- Intro Hiruzen memakai HanJinchuriki. Hidan dan Chiyo mengutamakan empat klip per karakter yang identik dengan folder Intro dari nswos_ninja_legends_extracted. Diamond KonohamaruAdult dikalibrasi di `select_diamond_faces.json`.
- DanzoAwakened memakai pose alternatif bersumber dari `raw_assets/branding/cutins/DanzoAwakened_CutIn.png` dengan lengan Sharingan terbuka dan mata kanan diperban. Sumber sebelumnya tersimpan di `NARSEN/archive/portraits-2026-12-13/`. Gunakan `python3 tools/build_nswos_ui.py --heroes DanzoAwakened` dan `nswos_user_cutin.build("DanzoAwakened")` untuk membangun ulang.
