# Mencuri SuPerSeNo | Catatan produksi Ustu

[Proyek Blender](../main/Trailer_Main.blend) · [Properti jalan](../assets/ustu/Morioh.blend) · [Lapangan RoboCup](../assets/ustu/Kickoff_RoboCup.blend) · [Kredit](../CREDITS.md) · [Repositori](https://github.com/DianDzzz/P3D-FP-BALITA)

## Peninjauan v4 · 28 Desember 2026

[Bahan teknis untuk Didan](Proses_Ustu_v4.pptx) · [Frame uji](screenshots/ustu/) · [Naskah dan waktu demo](#naskah-demo-ustu)

Bahan ini mengacu pada commit `71d3f24`. S04–S06 memakai M2A dari `0736eb0` untuk peninjauan. Revisi tangan Wayan, dubbing tim, dan narasi langsung Ustu belum tersedia. Periksa ulang setelah ketiganya masuk.

- Di S03, instans `Kost / Mai` menautkan 52 objek dari Kost beserta induknya. Koleksi Outline dinonaktifkan agar lapisan gelap tidak menutup figur saat dirender di Cycles.
- Di S04, `Phone / Charger` disembunyikan dari viewport dan render. Periksa frame 496, lalu kontak tangan dengan ponsel saat layar berganti di 509. Pada [frame 676](screenshots/ustu/0676.jpg), sebagian ponsel tertutup rambut. Periksa posisi ponsel terhadap rambut dan kepala pada 553–705 setelah pembaruan M2A.
- Di S07, seluruh antarmuka mengikuti `Layar | bidang LCD`. Periksa frame 994 dan 1034. Logo tetap di belakang tutup laptop.
- Render uji 1080p pada frame 1198, 1374 dan 151 membutuhkan 8,693, 3,462 dan 4,290 detik. Rata-rata 5,482 detik termasuk pemanasan GPU pada uji pertama, sehingga estimasi awal 1.536 frame sekitar 140 menit.
- Batch pertama mencakup 1–312 dan 1153–1536. Batch kedua mencakup 313–1152. Kedua proses berjalan bersamaan selama sekitar 34 menit. Seluruh 1.536 PNG 1080p lulus pemeriksaan urutan dan dekode. Setelah Wayan mengirim revisi, ganti koleksi M2A, terapkan kembali visibilitas dan koreksi normal tangan, lalu render ulang 433–936. Periksa batas 432/433 dan 936/937.

### Audio dan ekspor lokal

| Berkas di `renders/` | Kegunaan |
|---|---|
| `Mencuri_SuPerSeNo_v4_review.mp4` | Versi peninjauan 64 detik dengan suara panduan dan enam subtitle |
| `Mencuri_SuPerSeNo_v4_ME.mp4` | Gambar dan subtitle yang sama, dengan musik dan efek tanpa dialog |
| `Morioh_ME.wav` | Musik dan efek stereo 48 kHz untuk pencampuran |
| `S05_panduan.wav` | Potongan detik 23–35 untuk latihan pengisi suara |
| `Demo_Ustu_v4.mp4` | Rekaman layar dan hasil render dengan musik pelan, siap diberi narasi. Cuplikan api diperlambat untuk memperlihatkan pantulan |

Rekam masing-masing peran di jalur terpisah memakai headphone. Pertahankan jeda agar kedua jalur dapat dimulai pada detik 23. Teman mengucapkan baris 1–2 dan 4–6. Pemain menjawab pada baris 3. Pakai [waktu dialog](../audio/Dialog_ID.srt). Saat mencampur, terapkan filter telepon hanya pada suara teman dan gunakan jalur M&E sebagai latar agar suara panduan tidak terdengar dua kali. Perbarui kredit saat WAV tim tersedia.

## Naskah demo Ustu

**00–14 detik.** Saya memakai 25 kamera untuk sepuluh adegan. Di sini kamera mengikuti pemain dari belakang. Saat dia mendekati sekretariat, saya beralih ke lensa yang lebih lebar agar nama gedung terbaca.

**14–28 detik.** Saya mengatur daya lampu dengan keyframe supaya cahaya di sekitar tong ikut berkedip. Tekstur Noise empat dimensi menggerakkan nyala dan asap. Pantulan biru di jalan membuat warna jingga lebih menonjol.

**28–42 detik.** Saya memakai Codex untuk membantu menata adegan lewat Python di Blender. Cycles merender dua batch gambar. Saya memeriksa bingkai laptop supaya tulisan tetap di layar dan tidak menembus tutupnya.

**42–56 detik.** Saya menyelaraskan enam subtitle dengan dialog di detik 23 sampai 35. Musik saya kecilkan selama percakapan. Terakhir, FFmpeg menggabungkan gambar dan suara menjadi trailer berdurasi 64 detik.

Untuk latihan kelompok, alokasikan sekitar dua menit bagi Ustu, termasuk demo 56 detik. Jelaskan dua perbaikan dengan frame 496 dan 994. Putar trailer sekali saat bagian hasil. Target keseluruhan kelompok 10–15 menit.

## Membuka dan merender

Gunakan Blender 5.2 dengan struktur folder repositori tetap utuh. Unduh objek Git LFS sebelum membuka proyek dari klona baru. Blender memuat gedung, kamar beserta laptop, gerobak, ponsel, koleksi Morioh, dan arena RoboCup melalui tautan relatif. Salinan lokal geometri alat makan memakai material di scene utama.

- **01 | Morioh** memuat 25 kamera yang terikat pada marker, 10 koleksi shot, pencahayaan, dan campuran suara. Tekan Numpad 0 untuk melihat kamera aktif. Urutan PNG untuk video ini berada di `renders/v4frames/`.
- **02 | Edit MP4** memuat strip scene, audio, enam subtitle dan transisi. Pilih scene ini lalu Render Animation untuk membuat MP4 H.264 dengan audio AAC di `renders/`. Hasilnya dapat berbeda dari pratinjau karena pengaturan sampel dan pengolahan warna.
- **Morioh.blend** menyediakan tong, lampu jalan, dan barikade. Koleksi lapangan lama di sana tidak dipakai dalam trailer. Gunakan objek CTRL di masing-masing koleksi untuk mengatur posisi. Api dan percikan berada di S02 dalam file utama.
- **Kickoff_RoboCup.blend** menyediakan lapangan, bola, gawang, dua tim, meja, papan skor, serta baterai. Di scene utama, instans Kickoff_RoboCup memperbesar rumput, kedua tim, bola, dan gawang dengan skala 2×. Meja, kursi, laptop dan papan skor tetap memakai ukuran sumber. Kamera dan lampu arena sumber tidak ikut ditautkan.
- **Morioh_mix.wav** adalah campuran stereo 48 kHz sepanjang 64 detik. Teks dialog tersedia terpisah di [Dialog_ID.srt](../audio/Dialog_ID.srt). Berkas WAV lain merupakan rekaman sumber, termasuk pengulangan pengambilan dialog. Gunakan campuran untuk pemutaran.

## Urutan gambar

| Shot | Frame inklusif | Durasi | Gambar dan suara |
|---|---|---|---|
| S01 | 1–120 | 5 dtk | Kamera 27 mm turun dari atas lapangan menuju sekretariat di seberang jalan. |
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
- Versi peninjauan v4 menggunakan dua batch render untuk semua shot. Penyuntingan akhir di FFmpeg menggabungkan gambar, transisi, campuran audio dan enam subtitle permanen.

## Penyempurnaan gambar

- **[Lapangan di seberang sekretariat](screenshots/ustu/0032.png).** Antara tepi rumput dan aspal terdapat jarak 6,25 m. Jalur masuk menghadap zebra cross dan melewati trotoar serta pagar. Koleksi S01 | Taman olahraga memuat lingkungan arena. Render S01 dan bagian lebar S09 diperbarui setelah perubahan tata letak.

- **Kota dan kerusuhan.** Mobil, penyeberangan, kaleng bekas dan warna jendela yang bervariasi memberi detail pada jalan. Empat volume menyusun nyala di tong. Dua volume asap bergerak naik. Cahaya jingga berkedip di depan tong dan percikan mengikuti lintasan pendek.
- **Kamar.** Cahaya pantul biru dan hangat memisahkan siluet pemain dari dinding. Atribut mesh `Detail permukaan` mengurangi kekuatan normal map di tangan sesuai bobot tulang jari dan telapak. Perubahan ada pada salinan di scene utama.
- **Investigasi.** Kamera layar mulai pada 961. Huruf muncul satu per satu sejak 968. Kursor memilih CARI pada 1008, lalu hasil kedua memperlihatkan Gedung 7 pada 1014. Kamera berpindah ke papan pada 1045.
- **Sekretariat.** Dua lampu bergerak menyapu trotoar saat pemain berjalan. Kabut tipis, tanaman, kisi drainase dan pembatas reflektif membingkai jalurnya.
- **Warung.** Permukaan bakso dibuat tidak beraturan. Kuah memantulkan lampu, dengan tetes minyak, daun bawang dan bawang goreng di atasnya. Uap memakai dua volume bergerak. Lampu kanopi menghangatkan meja dan cahaya biru dari jalan memberi kontras.

## Bahan presentasi Ustu

[Enam slide dengan catatan pembicara](Bagian_Ustu.pptx) mengikuti urutan 1, 2, 7, 8, 9 dan 11 dalam presentasi kelompok. Putar video secara terpisah. Git mengabaikan folder `renders/`, jadi sertakan kedua MP4 saat menyerahkan berkas.

**Slide 1 dan 2.** Kelompok BALITA membuat trailer game untuk tugas Pemodelan 3D. Ustu menangani kamera, cahaya, properti jalan dan penyuntingan. Hadidan menangani lingkungan dan properti. Wayan menangani karakter dan animasi. Tampilkan [urutan gambar](Storyboard.jpg) untuk menjelaskan perubahan suasana dari kerusuhan di kota menuju percakapan pribadi.

**Slide 7.** Bandingkan geometri dengan hasil material. Profil melingkar membentuk tonjolan tong. Kaki barikade bersilang pada poros baja. Lengan lampu menyangga dua panel LED dan sirip pendingin. Lapangan sumber 11 × 8 meter menjadi 22 × 16 meter di scene utama. Arena ini memuat dua gawang dan delapan robot dari tim Sigmaban dan Booster K1.

| Model | Geometri | Material |
|---|---|---|
| Tong | [Mesh](Tong_mesh.jpg) | [Enamel dan baja](Tong_model.jpg) |
| Barikade | [Mesh](Barikade_mesh.jpg) | [Strip reflektif](Barikade_model.jpg) |
| Lampu jalan | [Mesh](Lampu_Jalan_mesh.jpg) | [Tiang](Lampu_Jalan_model.jpg) dan [detail optik](Optik_model.jpg) |
| Lapangan | [Mesh](Lapangan_Robot_mesh.jpg) | [Lapangan robot](Lapangan_Robot_model.jpg) |

**Slide 8.** Putar `renders/Mencuri_SuPerSeNo_v4_review.mp4` selama 64 detik. Untuk demonstrasi singkat, gunakan `renders/Demo_Ustu_v4.mp4` selama 56 detik. Render trailer memakai Cycles, OptiX pada RTX 4060 Laptop, 6 sampel per frame untuk S01–S09 dan 4 untuk judul, dengan denoising. File kerja menyimpan 32 sampel untuk render berikutnya.

**Slide 9.** Jelaskan pergantian layar pada 509 dan alasan menunda perpindahan kamera sampai 1394. Kendala lain saat produksi juga berkaitan dengan tekstur dan kamera. Tekstur kayu kamar merujuk ke folder Downloads pembuatnya. Material pengganti dibuat di scene utama agar aset sumber tetap utuh. Rak yang menutupi petunjuk dinaikkan. Sudut putar kamera di jendela dikoreksi dengan menyamakan tanda quaternion antar-keyframe.

**Slide 11.** Lihat [daftar sumber](../CREDITS.md). Efek api dan uap memakai shader volume dengan Noise 4D. Percikan memakai keyframe. Keduanya perlu dibedakan dari simulasi fisika. Model dan penataan scene dibuat secara prosedural dengan bantuan AI dan perlu dijelaskan apa adanya saat menilai syarat pemodelan mandiri.
