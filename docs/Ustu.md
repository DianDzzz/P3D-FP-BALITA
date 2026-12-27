# Mencuri SuPerSeNo | Catatan produksi Ustu

[Proyek Blender](../main/Trailer_Main.blend) · [Properti jalan](../assets/ustu/Morioh.blend) · [Lapangan RoboCup](../assets/ustu/Kickoff_RoboCup.blend) · [Kredit](../CREDITS.md) · [Repositori](https://github.com/DianDzzz/P3D-FP-BALITA)

## Membuka dan merender

Gunakan Blender 5.2 dengan struktur folder repositori tetap utuh. Unduh objek Git LFS sebelum membuka proyek dari klona baru. Blender memuat gedung, kamar beserta laptop, gerobak, ponsel, koleksi Morioh, dan arena RoboCup melalui tautan relatif. Salinan lokal geometri alat makan memakai material di scene utama.

- **01 | Morioh** memuat 25 kamera yang terikat pada marker, 10 koleksi shot, pencahayaan, dan campuran suara. Tekan Numpad 0 untuk melihat kamera aktif. Urutan PNG untuk video ini berada di `renders/graded/`.
- **02 | Edit MP4** memuat strip scene, audio, enam subtitle dan transisi. Pilih scene ini lalu Render Animation untuk membuat MP4 H.264 dengan audio AAC di `renders/`. Hasilnya dapat berbeda dari pratinjau karena pengaturan sampel dan pengolahan warna.
- **Morioh.blend** menyediakan tong, lampu jalan, dan barikade. Koleksi lapangan lama di sana tidak dipakai dalam trailer. Gunakan objek CTRL di masing-masing koleksi untuk mengatur posisi. Api dan percikan berada di S02 dalam file utama.
- **Kickoff_RoboCup.blend** menyediakan lapangan, bola, gawang, dua tim, meja, papan skor, serta baterai. Objek Kickoff_RoboCup di scene utama menempatkan semuanya sebagai satu instans. Kamera dan lampu arena sumber tidak ikut ditautkan.
- **Morioh_mix.wav** adalah campuran stereo 48 kHz sepanjang 64 detik. Teks dialog tersedia terpisah di [Dialog_ID.srt](../audio/Dialog_ID.srt). Berkas WAV lain merupakan rekaman sumber, termasuk pengulangan pengambilan dialog. Gunakan campuran untuk pemutaran.

## Urutan gambar

| Shot | Frame inklusif | Durasi | Gambar dan suara |
|---|---|---|---|
| S01 | 1–120 | 5 dtk | Kamera turun menghadap arena RoboCup, baliho, dan sekretariat saat senja. |
| S02 | 121–312 | 8 dtk | Tong terbakar, demonstran, barikade, baliho dan lampu yang padam. Sirene masuk menjelang pergantian shot. |
| S03 | 313–432 | 5 dtk | Kamera mendekati jendela dan berpindah ke meja kos. Transisi gelap menyamarkan perpotongan dengan kusen. |
| S04 | 433–552 | 5 dtk | Tangan pemain meraih ponsel. Layar padam pada frame 509. |
| S05 | 553–840 | 12 dtk | Dua suara berdialog. Kamera mengikuti wajah pemain lalu beralih ke petunjuk. |
| S06 | 841–936 | 4 dtk | Kamera menangkap reaksi pemain setelah mendengar rahasia. |
| S07 | 937–1152 | 9 dtk | Papan ketik, pencarian SUPERSENO di arsip kota, alamat Gedung 7 dan papan bukti. |
| S08 | 1153–1296 | 6 dtk | Kamera mengikuti pemain menuju sekretariat dan mendongak ke fasad malam. |
| S09 | 1297–1440 | 6 dtk | Detail bakso, denting sendok dan suapan pertama, lalu kamera mundur untuk memperlihatkan gerobak di depan gedung. |
| S10 | 1441–1536 | 4 dtk | Sapuan cahaya melintasi judul bertekstur logam. Garis merah membuka ke samping dan slogan naik perlahan. |

## Integrasi dan pemeriksaan

- Dinding `Gedung / mesh` dan detail `Gedung / building` memakai transformasi yang sama. Enam alamat gambar di `Gedung.blend` kini mengarah ke `//gedung-imported/Textures_LOD1_jpg/`. Pertahankan folder tekstur di samping file gedung.
- Baliho dan tiga koleksi animasi dari [Wayan](Wayan_Handover.md) masuk lewat Append. Perubahan pada sumber animasi setelah integrasi perlu diterapkan lagi di scene utama. Kamera S02 memperlihatkan poster lebih dekat pada frame 217–248.
- M2A aktif pada 433–936. Ponsel statis dan plane Calling disembunyikan. Layar panggilan masih aktif pada 508 dan gelap pada 509. Saat tangan meraih ponsel masih ada celah sekitar 3 mm pada 509 yang mengecil hingga kurang dari 1 mm pada 513.
- M2B aktif pada 1153–1296. Kamera mengikuti langkah pemain sebelum mendongak ke gedung. M2C aktif pada 1297–1440 dengan sendok animasi menggantikan `Spoon / Cube`. Kamera menunggu suapan pada 1374 sebelum beralih ke gambar lebar pada 1394.
- Semua shot kecuali S03 dirender ulang. S03 memakai urutan PNG sebelumnya. Penyuntingan akhir di FFmpeg menggabungkan gambar, transisi, campuran audio dan enam subtitle permanen.

## Penyempurnaan gambar

- **Kota dan kerusuhan.** Mobil, penyeberangan, kaleng bekas dan warna jendela yang bervariasi memberi detail pada jalan. Empat volume menyusun nyala di tong. Dua volume asap bergerak naik. Cahaya jingga berkedip di depan tong dan percikan mengikuti lintasan pendek.
- **Kamar.** Cahaya pantul biru dan hangat memisahkan siluet pemain dari dinding. Atribut mesh `Detail permukaan` mengurangi kekuatan normal map di tangan sesuai bobot tulang jari dan telapak. Perubahan ada pada salinan di scene utama.
- **Investigasi.** Kamera layar mulai pada 961. Huruf muncul satu per satu sejak 968. Kursor memilih CARI pada 1008, lalu hasil kedua memperlihatkan Gedung 7 pada 1014. Kamera berpindah ke papan pada 1045.
- **Sekretariat.** Dua lampu bergerak menyapu trotoar saat pemain berjalan. Kabut tipis, tanaman, kisi drainase dan pembatas reflektif membingkai jalurnya.
- **Warung.** Permukaan bakso dibuat tidak beraturan. Kuah memantulkan lampu, dengan tetes minyak, daun bawang dan bawang goreng di atasnya. Uap memakai dua volume bergerak. Lampu kanopi menghangatkan meja dan cahaya biru dari jalan memberi kontras.

## Bahan presentasi Ustu

[Enam slide dengan catatan pembicara](Bagian_Ustu.pptx) mengikuti urutan 1, 2, 7, 8, 9 dan 11 dalam presentasi kelompok. Putar video secara terpisah. Git mengabaikan folder `renders/`, jadi sertakan kedua MP4 saat menyerahkan berkas.

**Slide 1 dan 2.** Kelompok BALITA membuat trailer game untuk tugas Pemodelan 3D. Ustu menangani kamera, cahaya, properti jalan dan penyuntingan. Hadidan menangani lingkungan dan properti. Wayan menangani karakter dan animasi. Tampilkan [urutan gambar](Storyboard.jpg) untuk menjelaskan perubahan suasana dari kerusuhan di kota menuju percakapan pribadi.

**Slide 7.** Bandingkan geometri dengan hasil material. Profil melingkar membentuk tonjolan tong. Kaki barikade bersilang pada poros baja. Lengan lampu menyangga dua panel LED dan sirip pendingin. Lapangan 11 × 8 meter memuat dua gawang dan delapan robot dari tim Sigmaban dan Booster K1.

| Model | Geometri | Material |
|---|---|---|
| Tong | [Mesh](Tong_mesh.jpg) | [Enamel dan baja](Tong_model.jpg) |
| Barikade | [Mesh](Barikade_mesh.jpg) | [Strip reflektif](Barikade_model.jpg) |
| Lampu jalan | [Mesh](Lampu_Jalan_mesh.jpg) | [Tiang](Lampu_Jalan_model.jpg) dan [detail optik](Optik_model.jpg) |
| Lapangan | [Mesh](Lapangan_Robot_mesh.jpg) | [Lapangan robot](Lapangan_Robot_model.jpg) |

**Slide 8.** Putar `renders/Mencuri_SuPerSeNo.mp4` selama 64 detik. Untuk demonstrasi singkat, gunakan `renders/Demo_Ustu.mp4` selama 56 detik. Render trailer memakai Cycles, OptiX pada RTX 4060 Laptop, 6 sampel per frame untuk shot baru, 5 untuk S03 dan 4 untuk judul, dengan denoising. File kerja menyimpan 32 sampel untuk render berikutnya.

**Slide 9.** Jelaskan pergantian layar pada 509 dan alasan menunda perpindahan kamera sampai 1394. Kendala lain saat produksi juga berkaitan dengan tekstur dan kamera. Tekstur kayu kamar merujuk ke folder Downloads pembuatnya. Material pengganti dibuat di scene utama agar aset sumber tetap utuh. Rak yang menutupi petunjuk dinaikkan. Sudut putar kamera di jendela dikoreksi dengan menyamakan tanda quaternion antar-keyframe.

**Slide 11.** Lihat [daftar sumber](../CREDITS.md). Efek api dan uap memakai shader volume dengan Noise 4D. Percikan memakai keyframe. Keduanya perlu dibedakan dari simulasi fisika. Model dan penataan scene dibuat secara prosedural dengan bantuan AI dan perlu dijelaskan apa adanya saat menilai syarat pemodelan mandiri.
