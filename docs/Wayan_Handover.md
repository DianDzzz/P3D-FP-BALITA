# Handover Wayan · Mencuri SuPerSeNo

**Status** M0, M1 dan S04–S06, S08, S09 lulus verifikasi teknis dan review visual Wayan. Integrasi memakai Blender 5.2.1 dan timeline global 24 fps di scene **01 | Morioh**. Catatan izin distribusi tercantum di bawah.

| File produksi | Collection untuk Append | Action dan frame |
| --- | --- | --- |
| [Funny_Valentine_Billboard.blend](../assets/wayan/billboard/Funny_Valentine_Billboard.blend) | `Wayan - Funny Valentine Billboard` | Aset statis, S01–S02 |
| [SuperSeNo_Player_Rig_M0.blend](../assets/wayan/character/SuperSeNo_Player_Rig_M0.blend) | `SuPerSeNo Player` | Rig dasar. `M0 - Left Elbow Flex`, frame 1–31 pada 30 fps untuk validasi |
| [SuperSeNo_M2A_S04-S06.blend](../assets/wayan/animation/m2a/SuperSeNo_M2A_S04-S06.blend) | `Wayan \| M2A S04-S06` | `S04_AnswerPhone` 433–552, `S05_PhoneConversation` 553–840, `S06_Reaction` 841–936. Masing-masing memiliki Action `_Face`. `S04_PhonePickup` memegang pergantian layar dan socket. |
| [SuperSeNo_M2B_S08.blend](../assets/wayan/animation/m2b/SuperSeNo_M2B_S08.blend) | `Wayan \| M2B S08` | `S08_WalkToBuilding`, 1153–1296 |
| [SuperSeNo_M2C_S09.blend](../assets/wayan/animation/m2c/SuperSeNo_M2C_S09.blend) | `Wayan \| M2C S09` | `S09_EatingBakso` dan `S09_EatingBakso_Face`, 1297–1440 |

## Integrasi Ustu

Gunakan **File → Append → Collection** dan pilih collection produksi pada tabel. Pertahankan nomor frame. Aktifkan masing-masing karakter hanya pada shot yang memakainya karena NLA dapat menahan pose setelah strip. Kamera, lampu, dan set review berada di collection pendamping. Aset yang di-Append membawa material, gambar tertanam, rig, dan Action sendiri. Salinan material dan mesh dari proyek tim sudah lokal. Jejak path dari proses Append hanya menyimpan asal data.

- **S01–S02.** Baliho memakai **Billboard - Ground Pivot** di Z=0 dan muka poster menghadap −Y. Panel 6 × 3 m. Ganti baliho sementara jika sesuai edit dan periksa keterbacaan pada kedua kamera Ustu. Poster tersimpan dalam BLEND dan dapat diekstrak dengan **Unpack** di Image Editor.
- **S04–S06.** Gunakan **M2A | Room placement** bila blocking kost bergeser. Matikan ponsel statis dan plane **Calling** selama payload dipakai. Tampilan Rusdi Ban Dalam muncul sampai 508 melalui material handset dan berpindah ke layar gelap saat pickup di 509. Evaluasi di **Material Preview** atau render. Kamera review S06 menampilkan reaksi wajah. Kamera utama saat ini mengarah ke dokumen SUPERSENO, jadi tentukan cut wajah/insert saat integrasi.
- **S08.** **M2B | Route placement** berawal di (−2,20; 3,32; 0,137) m. Root motion 5,31 m mengikuti +Y menuju sekretariat. Kamera tracking menampilkan pemain kecil dan low-angle kedua mengalihkan framing ke fasad. Cek ukuran pemain pada kamera akhir.
- **S09.** Pertahankan **M2C | Seat placement** di (3,80; −3,27; −0,01) m selama meja dan bangku berada pada posisi sumber. Matikan **Spoon / Cube** statis selama S09. Pertahankan mangkuk, gerobak, uap, dan set tim. Suapan terjadi sekitar 1374, sesudah cut kamera 1361. Sendok produksi mengikuti socket tangan kanan sepanjang shot.

## Bukti dan provenance

Kelima BLEND lolos Reopen dan Append terisolasi. Aksi telepon, langkah, dan makan sudah melalui pemeriksaan kontak di Blender. Set review S09 memakai makanan statis. Bukti manual Wayan mencakup [M0 rig](screenshots/wayan/M0_Character_Rig_Validation.png), [M1 baliho](screenshots/wayan/M1_Billboard_Final.png), [M1 UV](screenshots/wayan/M1_Billboard_UV_Mapping.png), [M2A telepon](screenshots/wayan/M2A_Phone_Animation.png), [M2B jalan](screenshots/wayan/M2B_Walking_Animation.png), dan [M2C makan](screenshots/wayan/M2C_Eating_Bakso.png).

- **Avatar dan tekstur.** FBX Wolf3D beserta JPEG diffuse/normal berasal dari `Game Cerdas/Assets/ImportedAssets/Player/`. Prefab `PlayerFPS` mengonfirmasi aset pemain. Salinan tekstur identik dan tertanam pada rig M0 dan ketiga BLEND animasi. Model yang dikreditkan adalah listing Ready Player Me ID `f3a7ba3f857646598120cd195348cae6`. Tampilan listing yang dapat diperiksa mengonfirmasi atribusi, tetapi ketentuan lisensi untuk model persis ini belum ditemukan. Wayan melaporkan telah mendapat konfirmasi dari anggota tim yang menyediakan avatar bahwa distribusi avatar melalui GitHub diperbolehkan. Nama dan ketentuan lisensi spesifik belum terverifikasi. Paket delivery membawa mesh dan tekstur avatar di dalam BLEND. FBX dan JPEG sumber terpisah tidak disertakan. [Listing Ready Player Me](https://sketchfab.com/models/f3a7ba3f857646598120cd195348cae6/embed)
- **Baliho.** Geometri, layout, dan karikatur dibuat untuk proyek. Gambar referensi anime dan meme tidak disertakan. Karikatur menggambarkan Funny Valentine dari *Steel Ball Run*. Izin untuk publikasi penggambaran tersebut belum terkonfirmasi. [Profil karakter resmi](https://jojo-portal.com/anime/sbr/character/10/)
- **Set dan properti.** Phone, grafis incoming call, Bowl, Spoon, Fork, dan Sauce Bottle berasal dari aset/layout tim. Gerobak hynect dan laptop Godspeed tercatat sebagai **CC BY 4.0** di dokumen lisensi paket dan [Credits](../CREDITS.md). Pertahankan atribusi, tautan lisensi, dan catat adaptasi material, penempatan, serta pemakaian salinan untuk review. Gedung vrbn adalah aset Unity Asset Store di scene tim. Konfirmasi cakupan izin apabila ingin mempublikasikan seluruh repo dengan sumber gedung yang dapat diekstrak. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Unity Asset Store EULA](https://unity.com/legal/as-terms)
- **Animasi.** Pose karakter dibuat langsung pada rig M0. Klip jalan Game Cerdas hanya diperiksa. File produksi memakai Action custom.
