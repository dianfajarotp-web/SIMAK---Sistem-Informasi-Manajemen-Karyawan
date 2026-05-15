from utils.tampilan import kartu_mulai, kartu_akhir, baris_data


class Pengguna:
    def __init__(
        self,
        username,
        password,
        nama,
        role,
        tempat_lahir="-",
        tanggal_lahir="-",
        jenis_kelamin="-",
        agama="-",
        pendidikan_terakhir="-",
    ):
        self.username = username
        self.password = password
        self.nama = nama
        self.role = role
        self.tempat_lahir = tempat_lahir
        self.tanggal_lahir = tanggal_lahir
        self.jenis_kelamin = jenis_kelamin
        self.agama = agama
        self.pendidikan_terakhir = pendidikan_terakhir

    def login(self, username, password):
        username = username.strip().lower()
        password = password.strip()
        return self.username.lower() == username and self.password == password

    def tampilkan_profil(self):
        kartu_mulai("PROFIL PENGGUNA")
        baris_data("Nama Lengkap", self.nama)
        baris_data("Username", self.username)
        baris_data("Role", self.role)
        baris_data("Tempat Lahir", self.tempat_lahir)
        baris_data("Tanggal Lahir", self.tanggal_lahir)
        baris_data("Jenis Kelamin", self.jenis_kelamin)
        baris_data("Agama", self.agama)
        baris_data("Pendidikan Terakhir", self.pendidikan_terakhir)
        kartu_akhir()

    def to_dict(self):
        return {
            "tipe": self.__class__.__name__,
            "username": self.username,
            "password": self.password,
            "nama": self.nama,
            "role": self.role,
            "tempat_lahir": self.tempat_lahir,
            "tanggal_lahir": self.tanggal_lahir,
            "jenis_kelamin": self.jenis_kelamin,
            "agama": self.agama,
            "pendidikan_terakhir": self.pendidikan_terakhir,
        }


class AdminHRD(Pengguna):
    def __init__(
        self,
        username,
        password,
        nama,
        tempat_lahir="-",
        tanggal_lahir="-",
        jenis_kelamin="-",
        agama="-",
        pendidikan_terakhir="-",
    ):
        super().__init__(
            username,
            password,
            nama,
            "Admin HRD",
            tempat_lahir,
            tanggal_lahir,
            jenis_kelamin,
            agama,
            pendidikan_terakhir,
        )

    def daftar_menu(self):
        return [
            "Tambah Karyawan",
            "Lihat Daftar Karyawan",
            "Cari Karyawan",
            "Ubah Data Karyawan",
            "Hapus Karyawan",
            "Laporan Total Gaji",
            "Lihat Daftar Absensi",
            "Rekap Absensi",
            "Lihat Profil Saya",
            "Logout",
        ]
