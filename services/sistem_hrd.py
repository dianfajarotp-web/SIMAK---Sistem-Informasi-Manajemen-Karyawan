import json
import os
from datetime import datetime

from models.absensi import Absensi
from models.karyawan import Karyawan, KaryawanTetap, KaryawanKontrak, Manajer
from models.pengguna import AdminHRD
from utils.tampilan import kartu_mulai, kartu_akhir, baris_data, pesan_peringatan, garis


class SistemHRD:
    def __init__(self):
        folder_project = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.folder_data = os.path.join(folder_project, "data")
        self.file_pengguna = os.path.join(self.folder_data, "pengguna.json")
        self.file_absensi = os.path.join(self.folder_data, "absensi.json")
        self.daftar_pengguna = []
        self.daftar_absensi = []

        self.pastikan_file_data_ada()
        self.muat_pengguna()
        self.muat_absensi()

    def pastikan_file_data_ada(self):
        os.makedirs(self.folder_data, exist_ok=True)

        if not os.path.exists(self.file_pengguna):
            admin_awal = [
                {
                    "tipe": "AdminHRD",
                    "username": "admin",
                    "password": "admin123",
                    "nama": "Administrator HRD",
                    "role": "Admin HRD",
                    "tempat_lahir": "-",
                    "tanggal_lahir": "-",
                    "jenis_kelamin": "-",
                    "agama": "-",
                    "pendidikan_terakhir": "-",
                }
            ]
            self.simpan_json(self.file_pengguna, admin_awal)

        if not os.path.exists(self.file_absensi):
            self.simpan_json(self.file_absensi, [])

    def baca_json(self, nama_file):
        try:
            with open(nama_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def simpan_json(self, nama_file, data):
        with open(nama_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def muat_pengguna(self):
        self.daftar_pengguna = []
        data_pengguna = self.baca_json(self.file_pengguna)

        for data in data_pengguna:
            tipe = data.get("tipe", "")

            if tipe == "AdminHRD":
                objek = AdminHRD(
                    data.get("username", ""),
                    data.get("password", ""),
                    data.get("nama", ""),
                    data.get("tempat_lahir", "-"),
                    data.get("tanggal_lahir", "-"),
                    data.get("jenis_kelamin", "-"),
                    data.get("agama", "-"),
                    data.get("pendidikan_terakhir", "-"),
                )
            elif tipe == "KaryawanTetap":
                objek = KaryawanTetap(
                    data.get("username", ""),
                    data.get("password", ""),
                    data.get("nama", ""),
                    data.get("tempat_lahir", "-"),
                    data.get("tanggal_lahir", "-"),
                    data.get("jenis_kelamin", "-"),
                    data.get("agama", "-"),
                    data.get("pendidikan_terakhir", "-"),
                    data.get("id_karyawan", ""),
                    data.get("jabatan", ""),
                    data.get("departemen", ""),
                    data.get("gaji_pokok", 0),
                    data.get("tunjangan", 0),
                )
            elif tipe == "KaryawanKontrak":
                objek = KaryawanKontrak(
                    data.get("username", ""),
                    data.get("password", ""),
                    data.get("nama", ""),
                    data.get("tempat_lahir", "-"),
                    data.get("tanggal_lahir", "-"),
                    data.get("jenis_kelamin", "-"),
                    data.get("agama", "-"),
                    data.get("pendidikan_terakhir", "-"),
                    data.get("id_karyawan", ""),
                    data.get("jabatan", ""),
                    data.get("departemen", ""),
                    data.get("gaji_pokok", 0),
                    data.get("lama_kontrak", 0),
                )
            elif tipe == "Manajer":
                objek = Manajer(
                    data.get("username", ""),
                    data.get("password", ""),
                    data.get("nama", ""),
                    data.get("tempat_lahir", "-"),
                    data.get("tanggal_lahir", "-"),
                    data.get("jenis_kelamin", "-"),
                    data.get("agama", "-"),
                    data.get("pendidikan_terakhir", "-"),
                    data.get("id_karyawan", ""),
                    data.get("jabatan", ""),
                    data.get("departemen", ""),
                    data.get("gaji_pokok", 0),
                    data.get("tunjangan", 0),
                    data.get("bonus", 0),
                )
            else:
                continue

            self.daftar_pengguna.append(objek)

    def simpan_pengguna(self):
        data = [pengguna.to_dict() for pengguna in self.daftar_pengguna]
        self.simpan_json(self.file_pengguna, data)

    def muat_absensi(self):
        self.daftar_absensi = []
        data_absensi = self.baca_json(self.file_absensi)

        for data in data_absensi:
            objek = Absensi(
                data.get("id_karyawan", ""),
                data.get("username", ""),
                data.get("nama", ""),
                data.get("tanggal", ""),
                data.get("jam_masuk", "-"),
                data.get("jam_pulang", "-"),
                data.get("status", "Hadir"),
            )
            self.daftar_absensi.append(objek)

    def simpan_absensi(self):
        data = [absensi.to_dict() for absensi in self.daftar_absensi]
        self.simpan_json(self.file_absensi, data)

    def autentikasi(self, username, password):
        # Data pengguna dimuat ulang sebelum login agar akun baru yang tersimpan
        # di file JSON selalu bisa dikenali saat login.
        self.muat_pengguna()

        username = username.strip().lower()
        password = password.strip()

        for pengguna in self.daftar_pengguna:
            if pengguna.login(username, password):
                return pengguna
        return None

    def daftar_karyawan(self):
        return [pengguna for pengguna in self.daftar_pengguna if isinstance(pengguna, Karyawan)]

    def username_sudah_ada(self, username):
        for pengguna in self.daftar_pengguna:
            if pengguna.username.lower() == username.lower():
                return True
        return False

    def id_karyawan_sudah_ada(self, id_karyawan):
        return self.cari_karyawan(id_karyawan) is not None

    def tambah_karyawan(self, karyawan):
        self.daftar_pengguna.append(karyawan)
        self.simpan_pengguna()

    def cari_karyawan(self, kata_kunci):
        for karyawan in self.daftar_karyawan():
            if (
                karyawan.id_karyawan.lower() == kata_kunci.lower()
                or karyawan.username.lower() == kata_kunci.lower()
            ):
                return karyawan
        return None

    def hapus_karyawan(self, kata_kunci):
        karyawan = self.cari_karyawan(kata_kunci)
        if karyawan is None:
            return False

        self.daftar_pengguna.remove(karyawan)
        self.daftar_absensi = [
            absensi
            for absensi in self.daftar_absensi
            if absensi.id_karyawan.lower() != karyawan.id_karyawan.lower()
        ]
        self.simpan_pengguna()
        self.simpan_absensi()
        return True

    def tampilkan_daftar_karyawan(self):
        karyawan_list = self.daftar_karyawan()

        if len(karyawan_list) == 0:
            pesan_peringatan("Belum ada data karyawan.")
            return

        for nomor, karyawan in enumerate(karyawan_list, start=1):
            kartu_mulai(f"RINGKASAN KARYAWAN KE-{nomor}")
            baris_data("ID Karyawan", karyawan.id_karyawan)
            baris_data("Nama", karyawan.nama)
            baris_data("Username", karyawan.username)
            baris_data("Role", karyawan.role)
            baris_data("Jabatan", karyawan.jabatan)
            baris_data("Departemen", karyawan.departemen)
            baris_data("Jenis", karyawan.jenis_karyawan())
            baris_data("Total Gaji", karyawan.format_rupiah(karyawan.hitung_gaji()))
            kartu_akhir()

    def format_rupiah(self, nilai):
        return f"Rp{nilai:,.0f}".replace(",", ".")

    def tampilkan_laporan_gaji(self):
        karyawan_list = self.daftar_karyawan()

        if len(karyawan_list) == 0:
            pesan_peringatan("Belum ada data karyawan.")
            return

        total_gaji = 0
        total_tetap = 0
        total_kontrak = 0
        total_manajer = 0

        for karyawan in karyawan_list:
            total_gaji += karyawan.hitung_gaji()

            if isinstance(karyawan, Manajer):
                total_manajer += 1
            elif isinstance(karyawan, KaryawanTetap):
                total_tetap += 1
            elif isinstance(karyawan, KaryawanKontrak):
                total_kontrak += 1

        kartu_mulai("LAPORAN TOTAL GAJI")
        baris_data("Karyawan Tetap", f"{total_tetap} orang")
        baris_data("Karyawan Kontrak", f"{total_kontrak} orang")
        baris_data("Manajer", f"{total_manajer} orang")
        baris_data("Total Karyawan", f"{len(karyawan_list)} orang")
        baris_data("Total Gaji", self.format_rupiah(total_gaji))
        kartu_akhir()

    def cari_absensi_hari_ini(self, karyawan):
        tanggal_hari_ini = datetime.now().strftime("%Y-%m-%d")

        for absensi in self.daftar_absensi:
            if absensi.id_karyawan == karyawan.id_karyawan and absensi.tanggal == tanggal_hari_ini:
                return absensi
        return None

    def absen_masuk(self, karyawan):
        if not isinstance(karyawan, Karyawan):
            return False, "Akun ini bukan karyawan, sehingga tidak dapat melakukan absensi."

        absensi = self.cari_absensi_hari_ini(karyawan)
        if absensi is not None:
            return False, "Kamu sudah melakukan absen masuk hari ini."

        sekarang = datetime.now()
        data_absensi = Absensi(
            karyawan.id_karyawan,
            karyawan.username,
            karyawan.nama,
            sekarang.strftime("%Y-%m-%d"),
            sekarang.strftime("%H:%M:%S"),
            "-",
            "Hadir",
        )
        self.daftar_absensi.append(data_absensi)
        self.simpan_absensi()
        return True, "Absen masuk berhasil disimpan."

    def absen_pulang(self, karyawan):
        if not isinstance(karyawan, Karyawan):
            return False, "Akun ini bukan karyawan, sehingga tidak dapat melakukan absensi."

        absensi = self.cari_absensi_hari_ini(karyawan)
        if absensi is None:
            return False, "Kamu belum melakukan absen masuk hari ini."

        if absensi.jam_pulang != "-":
            return False, "Kamu sudah melakukan absen pulang hari ini."

        absensi.jam_pulang = datetime.now().strftime("%H:%M:%S")
        self.simpan_absensi()
        return True, "Absen pulang berhasil disimpan."

    def riwayat_absensi_karyawan(self, karyawan):
        return [
            absensi
            for absensi in self.daftar_absensi
            if absensi.id_karyawan == karyawan.id_karyawan
        ]

    def tampilkan_riwayat_absensi_karyawan(self, karyawan):
        riwayat = self.riwayat_absensi_karyawan(karyawan)

        if len(riwayat) == 0:
            pesan_peringatan("Belum ada riwayat absensi.")
            return

        for nomor, absensi in enumerate(riwayat, start=1):
            kartu_mulai(f"RIWAYAT ABSENSI KE-{nomor}")
            baris_data("Tanggal", absensi.tanggal)
            baris_data("Jam Masuk", absensi.jam_masuk)
            baris_data("Jam Pulang", absensi.jam_pulang)
            baris_data("Status", absensi.status)
            kartu_akhir()

    def tampilkan_semua_absensi(self):
        if len(self.daftar_absensi) == 0:
            pesan_peringatan("Belum ada data absensi.")
            return

        for nomor, absensi in enumerate(self.daftar_absensi, start=1):
            kartu_mulai(f"DATA ABSENSI KE-{nomor}")
            baris_data("ID Karyawan", absensi.id_karyawan)
            baris_data("Nama", absensi.nama)
            baris_data("Tanggal", absensi.tanggal)
            baris_data("Jam Masuk", absensi.jam_masuk)
            baris_data("Jam Pulang", absensi.jam_pulang)
            baris_data("Status", absensi.status)
            kartu_akhir()

    def tampilkan_rekap_absensi(self):
        if len(self.daftar_absensi) == 0:
            pesan_peringatan("Belum ada data absensi.")
            return

        rekap = {}

        for absensi in self.daftar_absensi:
            if absensi.id_karyawan not in rekap:
                rekap[absensi.id_karyawan] = {
                    "nama": absensi.nama,
                    "jumlah_hadir": 0,
                    "belum_pulang": 0,
                }

            rekap[absensi.id_karyawan]["jumlah_hadir"] += 1
            if absensi.jam_pulang == "-":
                rekap[absensi.id_karyawan]["belum_pulang"] += 1

        kartu_mulai("REKAP ABSENSI KARYAWAN")
        for id_karyawan, data in rekap.items():
            baris_data("ID Karyawan", id_karyawan)
            baris_data("Nama", data["nama"])
            baris_data("Jumlah Hadir", f"{data['jumlah_hadir']} hari")
            baris_data("Belum Absen Pulang", f"{data['belum_pulang']} hari")
            garis()
        kartu_akhir()
