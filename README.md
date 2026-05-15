# SIMAK - Sistem Informasi Manajemen Karyawan

Aplikasi terminal Python untuk manajemen karyawan, akun login karyawan, absensi, dan laporan gaji.

## Akun Awal

Akun awal tidak ditampilkan di aplikasi. Gunakan akun berikut untuk masuk pertama kali:

- Username: `admin`
- Password: `admin123`

## Fitur Utama

- Login Admin HRD
- Tambah karyawan sekaligus akun login
- Karyawan Tetap, Karyawan Kontrak, dan Manajer
- Lihat, cari, ubah, dan hapus karyawan
- Laporan total gaji
- Absensi masuk dan pulang
- Riwayat absensi karyawan
- Rekap absensi
- Penyimpanan data JSON

## Cara Menjalankan

Buka terminal di folder project, lalu jalankan:

```bash
python main.py
```

## Catatan OOP

Project ini tetap menerapkan inheritance, `super()`, dan subtyping melalui struktur class:

```text
Pengguna
├── AdminHRD
└── Karyawan
    ├── KaryawanTetap
    ├── KaryawanKontrak
    └── Manajer
```
