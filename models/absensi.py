from datetime import datetime
from utils.tampilan import kartu_mulai, kartu_akhir, baris_data


class Absensi:
    def __init__(self, id_karyawan, username, nama, tanggal=None, jam_masuk="-", jam_pulang="-", status="Hadir"):
        sekarang = datetime.now()
        self.id_karyawan = id_karyawan
        self.username = username
        self.nama = nama
        self.tanggal = tanggal if tanggal is not None else sekarang.strftime("%Y-%m-%d")
        self.jam_masuk = jam_masuk
        self.jam_pulang = jam_pulang
        self.status = status

    def to_dict(self):
        return {
            "id_karyawan": self.id_karyawan,
            "username": self.username,
            "nama": self.nama,
            "tanggal": self.tanggal,
            "jam_masuk": self.jam_masuk,
            "jam_pulang": self.jam_pulang,
            "status": self.status,
        }

    def tampilkan_absensi(self):
        kartu_mulai(f"ABSENSI - {self.nama}")
        baris_data("ID Karyawan", self.id_karyawan)
        baris_data("Username", self.username)
        baris_data("Nama", self.nama)
        baris_data("Tanggal", self.tanggal)
        baris_data("Jam Masuk", self.jam_masuk)
        baris_data("Jam Pulang", self.jam_pulang)
        baris_data("Status", self.status)
        kartu_akhir()
