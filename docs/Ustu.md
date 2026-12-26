# Mencuri SuPerSeNo | Catatan produksi Ustu

[Proyek Blender](../main/Trailer_Main.blend) · [Properti jalan](../assets/ustu/Morioh.blend) · [Lapangan RoboCup](../assets/ustu/Kickoff_RoboCup.blend) · [Kredit](../CREDITS.md) · [Repositori](https://github.com/DianDzzz/P3D-FP-BALITA)

## Membuka dan merender

Gunakan Blender 5.2 dengan struktur folder repositori tetap utuh. Unduh objek Git LFS sebelum membuka proyek dari klona baru. Blender memuat gedung, kamar beserta laptop, gerobak, ponsel, koleksi Morioh, dan arena RoboCup melalui tautan relatif. Salinan lokal geometri alat makan memakai material di scene utama.

- **01 | Morioh** memuat 20 kamera yang terikat pada marker, 10 koleksi shot, pencahayaan, dan campuran suara. Tekan Numpad 0 untuk melihat kamera aktif. Urutan frame PNG berada di `renders/frames/`.
- **02 | Edit MP4** memuat strip scene, audio, enam subtitle dan transisi. Pilih scene ini lalu Render Animation untuk membuat MP4 H.264 dengan audio AAC di `renders/`. Hasilnya dapat berbeda dari pratinjau karena pengaturan sampel dan pengolahan warna.
- **Morioh.blend** menyediakan tong, lampu jalan, dan barikade. Koleksi lapangan lama di sana tidak dipakai dalam trailer. Gunakan objek CTRL di masing-masing koleksi untuk mengatur posisi. Api dan percikan berada di S02 dalam file utama.
- **Kickoff_RoboCup.blend** menyediakan lapangan, bola, gawang, dua tim, meja, papan skor, serta baterai. Objek Kickoff_RoboCup di scene utama menempatkan semuanya sebagai satu instans. Kamera dan lampu arena sumber tidak ikut ditautkan.
- **Morioh_mix.wav** adalah campuran stereo 48 kHz sepanjang 64 detik. Teks dialog tersedia terpisah di [Dialog_ID.srt](../audio/Dialog_ID.srt). Berkas WAV lain merupakan rekaman sumber, termasuk pengulangan pengambilan dialog. Gunakan campuran untuk pemutaran.

## Urutan gambar

| Shot | Frame inklusif | Durasi | Gambar dan suara |
|---|---|---|---|
| S01 | 1–120 | 5 dtk | Kamera turun menghadap arena RoboCup, baliho, dan sekretariat saat senja. |
| S02 | 121–312 | 8 dtk | Tong terbakar, demonstran, barikade, lalu lampu padam. Sirene masuk menjelang pergantian shot. |
| S03 | 313–432 | 5 dtk | Kamera mendekati jendela dan berpindah ke meja kost. Transisi gelap menyamarkan perpotongan dengan kusen. |
| S04 | 433–552 | 5 dtk | Fokus pada panggilan masuk, lalu meja dan laptop. |
| S05 | 553–840 | 12 dtk | Percakapan dua suara bergerak dari ponsel ke laptop dan papan bukti. |
| S06 | 841–936 | 4 dtk | Kamera mendekati nama dokumen SUPERSENO. |
| S07 | 937–1152 | 9 dtk | Empat potongan menampilkan papan ketik, nama kota, alamat tujuan, dan hubungan antarbukti. |
| S08 | 1153–1296 | 6 dtk | Kamera bergerak mendekati sekretariat dan mendongak ke fasad malam. |
| S09 | 1297–1440 | 6 dtk | Detail bakso dan bunyi sendok, lalu kamera mundur untuk memperlihatkan gerobak di depan gedung. |
| S10 | 1441–1536 | 4 dtk | Judul, tagline, dan aksen musik penutup. |

## Bahan presentasi Ustu

**Slide 1 dan 2.** Kelompok BALITA membuat trailer game untuk tugas Pemodelan 3D. Ustu menangani kamera, cahaya, properti jalan dan penyuntingan. Hadidan menangani lingkungan dan properti. Wayan menangani karakter dan animasi. Tampilkan [urutan gambar](Storyboard.jpg) untuk menjelaskan perubahan suasana dari kerusuhan di kota menuju percakapan pribadi.

**Slide 7.** Bandingkan geometri dengan hasil material. Profil melingkar membentuk tonjolan tong. Kaki barikade bersilang pada poros baja. Lengan lampu menyangga dua panel LED dan sirip pendingin. Lapangan 11 × 8 meter memuat dua gawang dan delapan robot dari tim Sigmaban dan Booster K1.

| Model | Geometri | Material |
|---|---|---|
| Tong | [Mesh](Tong_mesh.jpg) | [Enamel dan baja](Tong_model.jpg) |
| Barikade | [Mesh](Barikade_mesh.jpg) | [Strip reflektif](Barikade_model.jpg) |
| Lampu jalan | [Mesh](Lampu_Jalan_mesh.jpg) | [Tiang](Lampu_Jalan_model.jpg) dan [detail optik](Optik_model.jpg) |
| Lapangan | [Mesh](Lapangan_Robot_mesh.jpg) | [Lapangan robot](Lapangan_Robot_model.jpg) |

**Slide 8.** Putar `renders/Mencuri_SuPerSeNo_v2.mp4` selama 64 detik. Untuk demonstrasi singkat, gunakan `renders/Demo_Ustu.mp4` selama 32 detik. Render trailer memakai Cycles, OptiX pada RTX 4060 Laptop, 5 sampel per frame untuk S01–S09 dan 2 untuk judul, dengan denoising. File kerja menyimpan 32 sampel untuk render berikutnya.

**Slide 9.** Tekstur kayu kamar merujuk ke folder Downloads pembuatnya. Material pengganti dibuat di scene utama agar aset sumber tetap utuh. Rak yang menutupi petunjuk dinaikkan. Sudut putar kamera di jendela dikoreksi dengan menyamakan tanda quaternion antar-keyframe.

**Slide 11.** Lihat [daftar sumber](../CREDITS.md). Efek api dan uap memakai shader volume dengan Noise 4D. Percikan memakai keyframe. Keduanya perlu dibedakan dari simulasi fisika. Model dan penataan scene dibuat secara prosedural dengan bantuan AI dan perlu dijelaskan apa adanya saat menilai syarat pemodelan mandiri.

## Integrasi yang masih menunggu tim

Versi ini menggunakan baliho tipografi dan massa berupa siluet. Rig serta aksi pemain dari Wayan belum ada di repositori saat produksi. S04–S09 menggunakan properti dan sudut pandang kamera sebagai pengganti aksi mengangkat telepon, bereaksi, berjalan, dan makan. Setelah rig masuk, sesuaikan fokus kamera dan posisi tangan terhadap ponsel dan sendok. Periksa lagi perpotongan objek dan render ulang shot yang berubah.


