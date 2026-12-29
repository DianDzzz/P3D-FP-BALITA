# Mencuri SuPerSeNo | Catatan produksi Ustu

[Proyek Blender](../main/Trailer_Main.blend) · [Properti jalan](../assets/ustu/Morioh.blend) · [Lapangan RoboCup](../assets/ustu/Kickoff_RoboCup.blend) · [Kredit](../CREDITS.md) · [Repositori](https://github.com/DianDzzz/P3D-FP-BALITA)

## Proses Ustu di Blender · v6

[Buka proyek v6](../main/Trailer_Main_v6.blend) dengan Blender 5.2. Tangkapan layar ini berasal dari jendela Blender yang dibuka lewat skrip. Gambar lama dengan nama angka tetap tersedia untuk membandingkan hasil render v5.

### Pemodelan properti jalan

Di [Morioh.blend](../assets/ustu/Morioh.blend), sisi kiri memperlihatkan garis mesh dan sisi kanan memperlihatkan warna material di viewport Solid.

[![Mesh dan material tong baja](screenshots/ustu/Model_Tong.png)](screenshots/ustu/Model_Tong.png)

- [Tong baja](screenshots/ustu/Model_Tong.png) memperlihatkan profil melingkar, penguat horizontal dan lubang ventilasi.
- [Barikade](screenshots/ustu/Model_Barikade.png) memperlihatkan kaki silang, papan bergaris dan lampu peringatan.
- [Lampu jalan](screenshots/ustu/Model_Lampu_Jalan.png) memperlihatkan tiang, penyangga diagonal dan rumah LED.

### Kamera, pencahayaan, render dan penyuntingan

[![Kamera telepon dan panel fokus di Blender](screenshots/ustu/U3_Fokus_Kamera.png)](screenshots/ustu/U3_Fokus_Kamera.png)

| Tampilan Blender | Frame | Yang diperiksa |
|---|---:|---|
| [Lapangan RoboCup](screenshots/ustu/U1_Lapangan_RoboCup.png) | 32 | Skala lapangan dan jarak dari gedung di seberang jalan |
| [Pencahayaan tong](screenshots/ustu/U2_Pencahayaan_Api.png) | 161 | Keyframe daya lampu Api. Volume disembunyikan di viewport Solid agar properti terlihat |
| [Fokus kamera](screenshots/ustu/U3_Fokus_Kamera.png) | 676 | Target fokus mengikuti tulang RightEye saat pemain menelepon |
| [Layar laptop](screenshots/ustu/U4_Antarmuka_Laptop.png) | 1034 | Teks hasil pencarian mengikuti kemiringan bidang LCD |
| [Kamera sekretariat](screenshots/ustu/U5_Kamera_Sekretariat.png) | 1225 | Pergantian ke sudut lebar agar nama gedung terbaca |
| [Pengaturan Cycles](screenshots/ustu/U6_Cycles_Render.png) | 1374 | Sampling adaptif dan batas sampel di panel Render |
| [Shader api](screenshots/ustu/U7_Shader_Api.png) | 161 | Hubungan Noise 4D, warna, kerapatan dan emisi pada Pijar 0 |
| [Audio dan subtitle](screenshots/ustu/U8_Edit_Audio_Subtitle.png) | 676 | Enam strip teks, strip scene dan gelombang audio di Video Sequencer |

V6 memakai Cycles dengan sampling adaptif hingga 64 sampel, OpenImageDenoise, batas delapan pantulan dan dua pantulan volume. Lapisan Pijar 3 disembunyikan dari sinar kamera untuk menghilangkan bidang gelap di api. Tiga lapisan lain membentuk nyala. Kamera close-up mengikuti mata pemain. Cahaya tambahan membentuk kontur wajah dan jaket, serta pantulan pada logam dan jalan. V6 mempertahankan musik, efek dan waktu dialog v5. Ustu mengisi lima baris teman dan Didan menjawab pada baris ketiga. [Rekaman Ustu](../audio/line_friend.wav) sudah diselaraskan selama 12 detik mulai detik 23. Efek telepon diterapkan saat pencampuran.

### Hasil lokal v6

Putar `renders/Mencuri_SuPerSeNo_v6.mp4` untuk trailer dengan dialog atau `renders/Mencuri_SuPerSeNo_v6_ME.mp4` untuk musik dan efek saja. Kedua video berdurasi 64 detik pada 1920 × 1080 dan 24 fps, termasuk enam subtitle. Seluruh 1.536 PNG dan kedua MP4 berhasil didekode. Perbandingan adegan tong ada di `renders/Api_v5_v6.mp4`. Folder `renders/` diabaikan Git.

## Peninjauan v5 · 29 Desember 2026

[Bahan teknis untuk Didan](Proses_Ustu_v5.pptx) · [Kontak tangan dan ponsel](screenshots/ustu/M2A_v5.jpg) · [Naskah demo](#naskah-demo-ustu)

Versi lokal menggunakan basis `ee348b8`. M2A revisi Wayan dari `e0e3cfc` tampil pada 433–936. Koreksi normal di area jari diterapkan pada salinan di scene utama. Rig sumber tetap utuh.

- Di S03, instans `Kost / Mai` menautkan 52 objek beserta induknya. Koleksi Outline dinonaktifkan agar lapisan gelap tidak menutup figur di Cycles.
- Di S04, `Phone / Charger` disembunyikan dari viewport dan render. Pada 496, 509, 520, 530, 560, 676 dan 705, uji geometri tidak menemukan perpotongan permukaan avatar dengan badan ponsel. Minta Wayan dan Didan memeriksa genggaman, rambut, posisi ponsel di telinga dan transisi 432/433 serta 936/937 di `Ustu_M2A_e0e3cfc.zip`.
- Di S07, antarmuka mengikuti bidang layar laptop. Periksa teks di frame 994 dan 1034. Logo tetap di belakang tutup laptop.
- Dua proses Cycles berjalan bersamaan. Proses kamar mendahulukan 433–936, lalu 313–432 dan 937–1152. Proses kedua merender 1–312 dan 1153–1536. Semua frame menggunakan 16 sampel, OptiX dan denoising pada 1920 × 1080.
- Render selesai dalam sekitar 77 menit. Semua 1.536 PNG lulus pemeriksaan urutan, resolusi dan dekode. Kedua MP4 terverifikasi 64 detik pada 24 fps dengan audio AAC.
- Uji klona lokal mencocokkan ukuran dan SHA-256 dari 110 objek LFS, lalu membuka scene dengan perubahan lokal. Sesudah push, tim masih perlu menguji klona dari GitHub.

### Audio dan ekspor lokal

| Berkas di `renders/` | Kegunaan |
|---|---|
| `Mencuri_SuPerSeNo_v5.mp4` | Trailer 64 detik, suara Didan dan panduan teman, enam subtitle permanen |
| `Mencuri_SuPerSeNo_v5_ME.mp4` | Gambar dan subtitle yang sama, musik dan efek tanpa dialog |
| `ME_v5.wav` | Latar stereo 48 kHz sejak detik 0, termasuk *Heartache* dan lima efek suara |
| `Didan_v5.wav` | Pemain, baris 3, tanpa filter telepon |
| `Teman_panduan_v5.wav` | Lima baris sementara dengan filter telepon |
| `Demo_Ustu_v5.mp4` | Demo 56 detik untuk narasi langsung. Cuplikan api diperlambat agar pantulannya terlihat |

Untuk menyusun ulang v6, gunakan satu latar M&E. Letakkan `Ustu_telepon_v6.wav` dan `Didan_v5.wav` pada detik 23 sesuai [waktu dialog](../audio/Dialog_ID.srt). Keduanya berdurasi 12 detik dan sudah menyertakan jeda.

## Naskah demo Ustu

**00–14 detik.** Saya memakai 25 kamera untuk sepuluh adegan. Di sini kamera mengikuti pemain dari belakang. Saat dia mendekati sekretariat, saya beralih ke lensa yang lebih lebar agar nama gedung terbaca.

**14–28 detik.** Saya mengatur daya lampu dengan keyframe supaya cahaya di sekitar tong ikut berkedip. Tekstur Noise empat dimensi menggerakkan nyala dan asap. Pantulan biru di jalan membuat warna jingga lebih menonjol.

**28–42 detik.** Saya memakai Codex untuk membantu menata adegan lewat Python di Blender. Cycles merender dua batch dengan 16 sampel per frame. Saya memeriksa bingkai laptop supaya tulisan tetap di layar dan tidak menembus tutupnya.

**42–56 detik.** Saya menyelaraskan enam subtitle dengan dialog di detik 23 sampai 35. Didan mengisi suara pemain. Saya mengisi suara teman dengan efek telepon. Terakhir, FFmpeg menggabungkan gambar dan suara menjadi trailer berdurasi 64 detik.

Untuk latihan kelompok, alokasikan sekitar dua menit bagi Ustu, termasuk demo 56 detik. Jelaskan dua perbaikan dengan frame 496 dan 994. Putar trailer sekali saat bagian hasil. Target keseluruhan kelompok 10–15 menit.

## Membuka dan merender

Gunakan Blender 5.2 dengan struktur folder repositori tetap utuh. Unduh objek Git LFS sebelum membuka proyek dari klona baru. Blender memuat gedung, kamar beserta laptop, gerobak, ponsel, koleksi Morioh, dan arena RoboCup melalui tautan relatif. Salinan lokal geometri alat makan memakai material di scene utama.

- **01 | Morioh** memuat 25 kamera yang terikat pada marker, 10 koleksi shot, pencahayaan, dan campuran suara. Tekan Numpad 0 untuk melihat kamera aktif. Urutan PNG untuk video ini berada di `renders/v5frames/`.
- **02 | Edit MP4** memuat strip scene, audio, enam subtitle dan transisi. Pilih scene ini lalu Render Animation untuk membuat MP4 H.264 dengan audio AAC di `renders/`. Hasilnya dapat berbeda dari pratinjau karena transisi dan pengolahan warna di FFmpeg.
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
- M2A aktif pada 433–936. Ponsel statis dan plane Calling disembunyikan. Layar panggilan masih aktif pada 508 dan gelap pada 509.
- M2B aktif pada 1153–1296. Kamera mengikuti langkah pemain sebelum mendongak ke gedung. M2C aktif pada 1297–1440 dengan sendok animasi menggantikan `Spoon / Cube`. Kamera menunggu suapan pada 1374 sebelum beralih ke gambar lebar pada 1394.
- Versi peninjauan v5 menggunakan dua batch render untuk semua shot. Penyuntingan akhir di FFmpeg menggabungkan gambar, transisi, campuran audio dan enam subtitle permanen.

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

**Slide 8.** Putar `renders/Mencuri_SuPerSeNo_v6.mp4` selama 64 detik. Untuk demonstrasi singkat, gunakan `renders/Demo_Ustu_v5.mp4` selama 56 detik. Render trailer memakai Cycles, OptiX pada RTX 4060 Laptop, sampling adaptif hingga 64 sampel per frame dan OpenImageDenoise.

**Slide 9.** Jelaskan pergantian layar pada 509 dan alasan menunda perpindahan kamera sampai 1394. Kendala lain saat produksi juga berkaitan dengan tekstur dan kamera. Tekstur kayu kamar merujuk ke folder Downloads pembuatnya. Material pengganti dibuat di scene utama agar aset sumber tetap utuh. Rak yang menutupi petunjuk dinaikkan. Sudut putar kamera di jendela dikoreksi dengan menyamakan tanda quaternion antar-keyframe.

**Slide 11.** Lihat [daftar sumber](../CREDITS.md). Efek api dan uap memakai shader volume dengan Noise 4D. Percikan memakai keyframe. Keduanya perlu dibedakan dari simulasi fisika. Model dan penataan scene dibuat secara prosedural dengan bantuan AI dan perlu dijelaskan apa adanya saat menilai syarat pemodelan mandiri.
