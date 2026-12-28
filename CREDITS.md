# Credits

## Audio dan produksi trailer

Musik instrumental, suasana kota, sirene, dering telepon, ketikan, denting mangkuk, dan dua suara fiktif dibuat dengan OpenAI Sound untuk proyek ini. Dialog diadaptasi dari naskah S05 dalam *Trailer Mencuri SuPerSeNo – Rencana P3D FP*. Penyuntingan, filter telepon, dan pencampuran audio menggunakan FFmpeg. Hasil campuran stereo ada di [Morioh_mix.wav](audio/Morioh_mix.wav) dan teks dialog di [Dialog_ID.srt](audio/Dialog_ID.srt).

**Status audio v4, 28 Desember 2026.** Kedua suara OpenAI Sound menjadi panduan sementara untuk enam baris S05 pada detik 23–35. Versi peninjauan memakai campuran tersebut. Versi M&E memuat musik dan efek tanpa dialog. Rekaman pengisi suara tim dan narasi demo belum tersedia. Tambahkan nama pengisi suara setelah rekaman mereka masuk ke versi akhir.

### Kontribusi Ustu

Ustu menggunakan Codex dan Python API Blender untuk membuat tong, barikade dan lampu jalan di [Morioh.blend](assets/ustu/Morioh.blend), material prosedural, model mobil, detail trotoar, api, asap, percikan, uap, siluet massa, antarmuka pencarian arsip, animasi judul, tata cahaya dan kamera. Ustu menyediakan [Kickoff_RoboCup.blend](assets/ustu/Kickoff_RoboCup.blend) berisi arena, robot Sigmaban dan Booster K1 serta perlengkapan pertandingan. [Catatan produksi](docs/Ustu.md) menjelaskan proses integrasi dan penyuntingan.

Scene utama menautkan gedung, kamar, gerobak dan ponsel dari berkas Didan. Tim menyesuaikan posisi dan material gerobak serta laptop dan memakai salinan properti untuk pengujian animasi. Ustu menautkan kembali hierarki figur Mai dari Kost, menonaktifkan lapisan garis luar di Cycles dan menyesuaikan antarmuka dengan bidang layar laptop. Kredit hynect dan Godspeed beserta lisensi CC BY 4.0 tercantum di bawah. Animasi pemain dan baliho Funny Valentine dari *Steel Ball Run* karya Hirohiko Araki mengikuti [serah terima Wayan](docs/Wayan_Handover.md). Tim masih perlu mengonfirmasi lisensi avatar dan izin publikasi baliho.

| Sumber OpenAI Sound dalam folder `audio/` | Penggunaan                  |
| ------------------------------------------- | --------------------------- |
| `music-64s-a455ded3153c.wav`              | Musik trailer dan demo      |
| `music-64s-4497e6b26175.wav`              | Suasana kota                |
| `music-9s-fd2761674858.wav`               | Sirene                      |
| `music-3.5s-fff3189faf5f.wav`             | Dering telepon              |
| `music-30s-5168e131a3f9.wav`              | Suara teman melalui telepon |
| `music-30s-e4e33feb654a.wav`              | Jawaban pemain              |
| `music-8.7s-6bea4a6c2d2b.wav`             | Ketikan                     |
| `music-6s-aab04553ab59.wav`               | Denting sendok dan mangkuk  |

## Aset eksternal

Dibawah adalah list asset yang kami gunakan dari online, terdapat dari Sketchfab, Poly Haven, 3dsky, Free3D, dan Unity Asset Store.

1. Karakter Utama: [sketchfab.com/3d-models/ready-player-me-male-avatar-vrchatgame-f3a7ba3f857646598120cd195348cae6](https://sketchfab.com/3d-models/ready-player-me-male-avatar-vrchatgame-f3a7ba3f857646598120cd195348cae6)
2. Gerobak Bakso, Botol Saus, Meja, Kursi, Mangkok, dan Kotak Tisu: [sketchfab.com/3d-models/pedagang-kaki-lima-street-vendor-8ac5dd0530304083abbc3a6afb72ced1](https://sketchfab.com/3d-models/pedagang-kaki-lima-street-vendor-8ac5dd0530304083abbc3a6afb72ced1) - This work is based on "Pedagang Kaki Lima / Street Vendor" (https://sketchfab.com/3d-models/pedagang-kaki-lima-street-vendor-8ac5dd0530304083abbc3a6afb72ced1) by hynect (https://sketchfab.com/afrizharyan) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
3. Gedung Pemerintah: [assetstore.unity.com/packages/3d/environments/urban/vrbn-studios-free-buildings-urp-bundle-001-264015](https://assetstore.unity.com/packages/3d/environments/urban/vrbn-studios-free-buildings-urp-bundle-001-264015)
4. Laptop Karakter Utama: [sketchfab.com/3d-models/laptop-3d-model-asus-tuf-dash-f15-2022-4e80289a455f403fabe181211b10b98e](https://sketchfab.com/3d-models/laptop-3d-model-asus-tuf-dash-f15-2022-4e80289a455f403fabe181211b10b98e) - This work is based on "LAPTOP 3D MODEL (Asus Tuf Dash F15 2022)" (https://sketchfab.com/3d-models/laptop-3d-model-asus-tuf-dash-f15-2022-4e80289a455f403fabe181211b10b98e) by Godspeed (https://sketchfab.com/godspeedx14) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
5. Tekstur kayu oak (Oak Wood Planks): Poly Haven, polyhaven.com, lisensi CC0, diunduh melalui add-on BlenderKit.
6. Faucet: This work is based on "Modern Faucet (high poly)" (https://sketchfab.com/3d-models/modern-faucet-high-poly-0982ad18e2fd4ab7abcb5f5a79ee70a7) by Elasta Kristya (https://sketchfab.com/luca3d) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
7. Shower: This work is based on "Shower Head" (https://sketchfab.com/3d-models/shower-head-fcdfe1acab85466ba32978bbf84dd038) by VioletBoom (https://sketchfab.com/violetboom) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
8. Toilet: This work is based on "Toilet" (https://sketchfab.com/3d-models/toilet-132a8ee2af3a40d39d270fbed3d3666c) by HippoStance (https://sketchfab.com/hippostance) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
9. Bidet: By LAKIOTIS, Royalty free. For commercial and personal projects, Unlimited usage forever, and Worldwide. [3dsky.org/3dmodels/show/bidet_hand_shower_991028_1](https://3dsky.org/3dmodels/show/bidet_hand_shower_991028_1)
10. Office Chair: By olektoolek. personal use only. [free3d.com/3d-model/office-chair-10-556679.html](https://free3d.com/3d-model/office-chair-10-556679.html)
11. Window: This work is based on "Window - 6MB" (https://sketchfab.com/3d-models/window-6mb-02676f3f1ddc4165b429667ac0323e39) by adventurer (https://sketchfab.com/ahmagh2e) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
12. Mai Sakurajima action figure: This work is based on "Mai Sakurajima - Seishun Buta Yarō" (https://sketchfab.com/3d-models/mai-sakurajima-seishun-buta-yaro-5bbb1b2c587c44f38afd9e12960fc1fb) by sniffli (https://sketchfab.com/snifflihail) licensed under CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)
13. Funny Valentine picture for Baliho: gambar merupakan hasil karya Hirohiko Araki Sensei tetapi hasil desain baliho merupakan pekerjaan sendiri, hanya karakter Funny Valentine yang kami gunakan.
14. Material BlenderKit (lisensi royalty free, kecuali disebutkan lain), dipakai pada kamar kost. Tautan: https://www.blenderkit.com/asset-gallery-detail/[id masing masing dibawah ini]
    - Brown tiles - caffelatte, oleh Flavio Croce (id 92e4454d-052b-49dd-a7ff-43c1c39ac4f5)
    - White Ceramic tiles, oleh Flavio Croce (id b749976b-e1e0-4fc8-8495-a5f7f2b70c6a)
    - Brushed Aluminum, oleh IJ Design Studio Jalili (id 5bcd79eb-fdd8-41c3-b6c2-2900f5d9c6a9)
    - Ceramic tiles, oleh Anna C (id 1a694c81-81a2-4071-bf58-abbdca6c981d)
    - Mattress 04, oleh Julio Sillet (id 8a60a4d7-07e2-4621-a87d-6ff7aa2ae049)
    - Mirror, oleh Arfat Ikhte Rohman (id c48c770f-b4ca-47d3-bafe-26066d93b941)
    - Moroccan Ceramic Tiles, oleh Abdelrahman Mohamed (id e70abfc4-1cca-44a6-8008-ff1a55753bf4)
    - Rough White Wall Plaster, oleh Can Of Textures (id f2648fcb-c4bb-473d-976c-3ec280dc4dd1)
    - Warm Beige Grunge Concrete, oleh stray designer (id 167bdc38-38d6-4336-893f-4aa02f5ae333)
    - White office wall, oleh Rafayellow Donatelo (id b5770297-5716-4fa1-94c5-6b4940386d52)
15. Heartache (Song): 🎶 Terms of Use of music in rendered video | 🎺 Feel free to use this in your own content as long as you provide proper credits to me, and the original artists/composers. Do not reupload these as is, or as part of compilation videos. I am not responsible for any copyright-related issues initiated by third parties. The original music is By Toby Fox but this version is the orchestral version By Karu. the song named Heartache for game undertale.