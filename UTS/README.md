# BEAUTIFUL NATURE
## Animasi Lanskap Alam 2D - UTS Grafika Komputer 2026

**Platform:** Python 3 + Tkinter  
**Target FPS:** 30  
**Library tambahan:** Tidak ada. Tkinter, math, random, dan time merupakan bagian dari instalasi standar Python.

## 1. Deskripsi Proyek
Beautiful Nature adalah aplikasi animasi grafika komputer 2D bertema pemandangan alam. Adegan menampilkan langit bergradasi, matahari, awan yang bergerak, pegunungan berlapis, air terjun, sungai dengan pantulan air, pepohonan, burung, kupu-kupu, dan ikan.

Tujuan proyek adalah menerapkan konsep dasar grafika komputer dan teknik animasi 2D menggunakan Python.

## 2. Materi Grafika Komputer yang Digunakan
1. **Sistem koordinat dan representasi objek 2D:** seluruh objek disusun berdasarkan koordinat X dan Y pada canvas.
2. **Algoritma garis DDA:** digunakan untuk menggambar sinar matahari, garis aliran air, rumput, sayap burung, dan detail lainnya.
3. **Algoritma lingkaran Midpoint Circle:** digunakan untuk batas matahari, percikan air, detail bunga, dan objek melingkar.
4. **Poligon dan geometric primitives:** digunakan untuk gunung, tebing, air terjun, sungai, badan ikan, dan bentuk daun.
5. **Transformasi geometri 2D:**
   - Translasi: perpindahan burung, kupu-kupu, awan, dan ikan.
   - Rotasi: perubahan orientasi bagian sayap kupu-kupu dan bentuk objek.
   - Scaling: perubahan ukuran bentuk saat dibuat dan ditransformasikan.
   - Refleksi: pembalikan bentuk relatif terhadap sumbu koordinat, diterapkan pada bentuk sayap/ekor.
6. **Animasi 2D:** menggunakan frame, target FPS 30, dan interval waktu.
7. **Layering dan Z-order:** objek digambar dari latar belakang menuju objek depan agar komposisi terlihat memiliki kedalaman.

## 3. Objek yang Bergerak
- Awan bergerak perlahan melintasi langit.
- Burung terbang dari kiri ke kanan.
- Kupu-kupu bergerak sambil mengepakkan sayap.
- Ikan berenang di sungai.
- Garis aliran air dan pantulan sungai berubah mengikuti frame.

Dengan demikian terdapat lebih dari dua objek/bagian objek yang mengalami pergerakan atau perubahan.

## 4. Struktur File
```text
beautiful_nature_project/
├── beautiful_nature.py
└── README.md
```

## 5. Cara Menjalankan di Thonny
1. Instal Python 3 jika belum tersedia.
2. Buka aplikasi Thonny.
3. Pilih **File > Open**.
4. Pilih file `beautiful_nature.py`.
5. Tekan **F5** atau klik tombol **Run**.
6. Jendela animasi Beautiful Nature akan muncul.

Tidak perlu menjalankan `pip install` karena program menggunakan library bawaan Python.

## 6. Kontrol Program
| Tombol | Fungsi |
|---|---|
| SPACE | Jeda / lanjut animasi |
| UP | Mempercepat animasi |
| DOWN | Memperlambat animasi |
| R | Mengatur ulang frame dan posisi objek |
| ESC | Keluar dari aplikasi |

## 7. Catatan
Target animasi adalah 30 FPS. FPS aktual dapat berubah bergantung pada kemampuan komputer dan proses rendering Tkinter. Program menggunakan bentuk geometris yang dibuat langsung melalui kode, sehingga tidak memerlukan aset gambar eksternal.
