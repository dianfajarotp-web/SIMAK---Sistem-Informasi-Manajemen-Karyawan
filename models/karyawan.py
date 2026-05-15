from models.pengguna import Pengguna
from utils.tampilan import kartu_mulai, kartu_akhir, baris_data


class Karyawan(Pengguna):
    def __init__(
        self,
        username,
        password,
        nama,
        role,
        tempat_lahir,
        tanggal_lahir,
        jenis_kelamin,
        agama,
        pendidikan_terakhir,
        id_karyawan,
        jabatan,
        departemen,
        gaji_pokok,
    ):
        super().__init__(
            username,
            password,
            nama,
            role,
            tempat_lahir,
            tanggal_lahir,
            jenis_kelamin,
            agama,
            pendidikan_terakhir,
        )
        self.id_karyawan = id_karyawan
        self.jabatan = jabatan
        self.departemen = departemen
        self.gaji_pokok = int(gaji_pokok)

    def format_rupiah(self, nilai):
        return f"Rp{nilai:,.0f}".replace(",", ".")

    def jenis_karyawan(self):
        return "Karyawan Umum"

    def hitung_gaji(self):
        return self.gaji_pokok

    def tampilkan_data_karyawan(self):
        kartu_mulai(f"DATA KARYAWAN - {self.nama}")
        baris_data("ID Karyawan", self.id_karyawan)
        baris_data("Nama Lengkap", self.nama)
        baris_data("Username", self.username)
        baris_data("Role Login", self.role)
        baris_data("Tempat Lahir", self.tempat_lahir)
        baris_data("Tanggal Lahir", self.tanggal_lahir)
        baris_data("Jenis Kelamin", self.jenis_kelamin)
        baris_data("Agama", self.agama)
        baris_data("Pendidikan Terakhir", self.pendidikan_terakhir)
        baris_data("Jabatan", self.jabatan)
        baris_data("Departemen", self.departemen)
        baris_data("Jenis Karyawan", self.jenis_karyawan())
        baris_data("Gaji Pokok", self.format_rupiah(self.gaji_pokok))
        baris_data("Total Gaji", self.format_rupiah(self.hitung_gaji()))
        kartu_akhir()

    def tampilkan_profil(self):
        kartu_mulai(f"PROFIL SAYA - {self.nama}")
        baris_data("Nama Lengkap", self.nama)
        baris_data("Username", self.username)
        baris_data("Role", self.role)
        baris_data("Tempat Lahir", self.tempat_lahir)
        baris_data("Tanggal Lahir", self.tanggal_lahir)
        baris_data("Jenis Kelamin", self.jenis_kelamin)
        baris_data("Agama", self.agama)
        baris_data("Pendidikan Terakhir", self.pendidikan_terakhir)
        baris_data("ID Karyawan", self.id_karyawan)
        baris_data("Jabatan", self.jabatan)
        baris_data("Departemen", self.departemen)
        baris_data("Jenis Karyawan", self.jenis_karyawan())
        baris_data("Total Gaji", self.format_rupiah(self.hitung_gaji()))
        kartu_akhir()

    def to_dict(self):
        data = super().to_dict()
        data.update(
            {
                "id_karyawan": self.id_karyawan,
                "jabatan": self.jabatan,
                "departemen": self.departemen,
                "gaji_pokok": self.gaji_pokok,
            }
        )
        return data


class KaryawanTetap(Karyawan):
    def __init__(
        self,
        username,
        password,
        nama,
        tempat_lahir,
        tanggal_lahir,
        jenis_kelamin,
        agama,
        pendidikan_terakhir,
        id_karyawan,
        jabatan,
        departemen,
        gaji_pokok,
        tunjangan,
    ):
        super().__init__(
            username,
            password,
            nama,
            "Karyawan",
            tempat_lahir,
            tanggal_lahir,
            jenis_kelamin,
            agama,
            pendidikan_terakhir,
            id_karyawan,
            jabatan,
            departemen,
            gaji_pokok,
        )
        self.tunjangan = int(tunjangan)

    def jenis_karyawan(self):
        return "Karyawan Tetap"

    def hitung_gaji(self):
        return self.gaji_pokok + self.tunjangan

    def tampilkan_data_karyawan(self):
        super().tampilkan_data_karyawan()
        kartu_mulai("RINCIAN TAMBAHAN")
        baris_data("Tunjangan", self.format_rupiah(self.tunjangan))
        kartu_akhir()

    def to_dict(self):
        data = super().to_dict()
        data["tunjangan"] = self.tunjangan
        return data


class KaryawanKontrak(Karyawan):
    def __init__(
        self,
        username,
        password,
        nama,
        tempat_lahir,
        tanggal_lahir,
        jenis_kelamin,
        agama,
        pendidikan_terakhir,
        id_karyawan,
        jabatan,
        departemen,
        gaji_pokok,
        lama_kontrak,
    ):
        super().__init__(
            username,
            password,
            nama,
            "Karyawan",
            tempat_lahir,
            tanggal_lahir,
            jenis_kelamin,
            agama,
            pendidikan_terakhir,
            id_karyawan,
            jabatan,
            departemen,
            gaji_pokok,
        )
        self.lama_kontrak = int(lama_kontrak)

    def jenis_karyawan(self):
        return "Karyawan Kontrak"

    def hitung_gaji(self):
        return self.gaji_pokok

    def tampilkan_data_karyawan(self):
        super().tampilkan_data_karyawan()
        kartu_mulai("RINCIAN TAMBAHAN")
        baris_data("Lama Kontrak", f"{self.lama_kontrak} bulan")
        kartu_akhir()

    def to_dict(self):
        data = super().to_dict()
        data["lama_kontrak"] = self.lama_kontrak
        return data


class Manajer(KaryawanTetap):
    def __init__(
        self,
        username,
        password,
        nama,
        tempat_lahir,
        tanggal_lahir,
        jenis_kelamin,
        agama,
        pendidikan_terakhir,
        id_karyawan,
        jabatan,
        departemen,
        gaji_pokok,
        tunjangan,
        bonus,
    ):
        super().__init__(
            username,
            password,
            nama,
            tempat_lahir,
            tanggal_lahir,
            jenis_kelamin,
            agama,
            pendidikan_terakhir,
            id_karyawan,
            jabatan,
            departemen,
            gaji_pokok,
            tunjangan,
        )
        self.role = "Manajer"
        self.bonus = int(bonus)

    def jenis_karyawan(self):
        return "Manajer"

    def hitung_gaji(self):
        return self.gaji_pokok + self.tunjangan + self.bonus

    def tampilkan_data_karyawan(self):
        Karyawan.tampilkan_data_karyawan(self)
        kartu_mulai("RINCIAN TAMBAHAN")
        baris_data("Tunjangan", self.format_rupiah(self.tunjangan))
        baris_data("Bonus", self.format_rupiah(self.bonus))
        kartu_akhir()

    def to_dict(self):
        data = super().to_dict()
        data["role"] = self.role
        data["bonus"] = self.bonus
        return data
