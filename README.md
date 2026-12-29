# Final Project Pemodelan 3D Kelompok BALITA

## Anggota:

1. Ustu Bina Syahdiba - 5054241001
2. Muhammad Hadidan Nurhaunan - 5054241016
3. Wayan Raditya Putra - 5054241029

## Deskripsi singkat:

Final Project kelompok kami adalah membuat trailer game "Mencuri SuPerSeNo" berdurasi 64 detik untuk mata kuliah Pemodelan 3D (Opsi 2: Video Animasi 3D). Trailer dibuat di Blender 5.2, dirender dengan Cycles pada 1920 x 1080, 24 fps, 1.536 frame, dan memakai 64 sampel.

File video hasil render (MP4 dengan dubbing dan musik) dikumpulkan terpisah dan tidak disimpan di repositori ini.

## Pembagian kerja

- Didan: kamar kost, phone, properti makanan (bowl, spoon, fork, sauce bottle), perbaikan gedung, material, dan repositori.
- Wayan: karakter, rigging, baliho, dan animasi karakter.
- Ustu: properti jalan, lapangan, kamera, cahaya, render, audio, dan penyuntingan.

## Isi repositori

| Folder | Isi |
| --- | --- |
| `main/` | `Trailer_Main.blend`, file utama yang menautkan semua aset |
| `assets/hadidan/` | Kost, phone, bowl, spoon, fork, sauce bottle, gedung, gerobak, laptop |
| `assets/wayan/` | Rig karakter, animasi telepon, berjalan dan makan, baliho |
| `assets/ustu/` | Morioh.blend (tong, barikade, lampu jalan) dan Kickoff_RoboCup.blend |
| `audio/` | Dialog, musik, efek suara, dan campuran audio `Morioh_mix.wav` |
| `textures/` | Tekstur layar phone buatan sendiri |
| `docs/` | Tangkapan layar proses dan storyboard |
| `CREDITS.md` | Daftar aset impor, lisensi, dan kredit audio |

## Cara membuka proyek

1. Pasang Git LFS, lalu jalankan `git lfs install` dan `git lfs pull` setelah clone. Tanpa langkah ini file .blend, gambar, dan audio hanya berupa file kecil berisi penunjuk.
2. Pakai Blender 5.2.
3. Jaga struktur folder tetap utuh, karena file utama memuat aset lewat tautan relatif.
4. Buka `main/Trailer_Main.blend`. Scene `01 | Morioh` berisi 25 kamera, cahaya, dan campuran audio untuk frame 1 sampai 1536.

## Versi Blender

Kelompok kami menggunakan versi blender 5.2.

## Objek Desain Sendiri

Objek yang kami desain sendiri untuk project kali ini adalah:

1. sendok
2. garpu
3. mangkok(beda dari mangkok asset gerobak bawaan)
4. botol saus(beda dari botol asset gerobak bawaan)
5. ponsel
6. baliho
7. tempat sampah
8. barikade
9. lampu jalan
10. kamar kost (rak, meja, kasur, lemari, lantai, dinding, atap, dan figur Rotom dibuat sendiri; toilet, shower, bidet, kursi, jendela, laptop, dan figur Sakurajima diimpor, lihat CREDITS.md)
11. lapangan bola

## Objek Impor

Objek yang kami impor terdapat semua pada file CREDITS.md
