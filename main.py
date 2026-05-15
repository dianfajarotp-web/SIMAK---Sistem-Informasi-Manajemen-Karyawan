from models.karyawan import Karyawan, KaryawanTetap, KaryawanKontrak, Manajer
from models.pengguna import AdminHRD
from services.sistem_hrd import SistemHRD
from utils.tampilan import (
    Warna,
    bersihkan_layar,
    judul_aplikasi,
    judul_halaman,
    subjudul,
    tampilkan_menu,
    input_tidak_kosong,
    input_angka,
    pilih_opsi,
    tekan_enter,
    konfirmasi,
    loading,
    pesan_sukses,
    pesan_error,
    pesan_info,
    pesan_peringatan,
    kartu_mulai,
    kartu_akhir,
    baris_data,
)


def proses_login(sistem):
    kesempatan = 3

    while kesempatan > 0:
        bersihkan_layar()
        judul_aplikasi()
        judul_halaman("Login Pengguna", "🔐")

        username = input(f"{Warna.CYAN}Username : {Warna.RESET}").strip()
        password = input(f"{Warna.CYAN}Password : {Warna.RESET}").strip()

        pengguna = sistem.autentikasi(username, password)

        if pengguna is not None:
            pesan_sukses(f"Login berhasil sebagai {pengguna.role}.")
            loading("Membuka menu")
            return pengguna

        kesempatan -= 1
        pesan_error("Username atau password salah!")
        pesan_peringatan(f"Sisa kesempatan login: {kesempatan}")

        if kesempatan > 0:
            tekan_enter()

    pesan_error("Login gagal 3 kali. Program dihentikan.")
    return None


def input_username_baru(sistem):
    while True:
        username = input_tidak_kosong("Masukkan Username       : ").lower()

        if " " in username:
            pesan_error("Username tidak boleh mengandung spasi!")
        elif sistem.username_sudah_ada(username):
            pesan_error("Username sudah digunakan. Gunakan username lain!")
        else:
            return username


def input_id_karyawan_baru(sistem):
    while True:
        id_karyawan = input_tidak_kosong("Masukkan ID Karyawan    : ").upper()

        if sistem.id_karyawan_sudah_ada(id_karyawan):
            pesan_error("ID karyawan sudah digunakan. Gunakan ID lain!")
        else:
            return id_karyawan


def input_biodata_pengguna():
    nama = input_tidak_kosong("Masukkan Nama Lengkap   : ")
    tempat_lahir = input_tidak_kosong("Masukkan Tempat Lahir   : ")
    tanggal_lahir = input_tidak_kosong("Masukkan Tanggal Lahir  : ")
    jenis_kelamin = pilih_opsi("Pilih jenis kelamin     : ", ["Laki-laki", "Perempuan"])
    agama = pilih_opsi(
        "Pilih agama             : ",
        ["Islam", "Kristen", "Katolik", "Hindu", "Buddha", "Konghucu", "Lainnya"],
    )
    pendidikan_terakhir = pilih_opsi(
        "Pilih pendidikan        : ",
        ["SMA/SMK", "D3", "S1", "S2", "S3", "Lainnya"],
    )

    return nama, tempat_lahir, tanggal_lahir, jenis_kelamin, agama, pendidikan_terakhir


def tambah_karyawan(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Tambah Karyawan", "+")

    jenis = pilih_opsi(
        "Pilih jenis karyawan    : ",
        ["Karyawan Tetap", "Karyawan Kontrak", "Manajer"],
    )

    subjudul("Data Akun Login", "🔐")
    username = input_username_baru(sistem)
    password = input_tidak_kosong("Masukkan Password       : ")

    subjudul("Biodata Karyawan", "👤")
    nama, tempat_lahir, tanggal_lahir, jenis_kelamin, agama, pendidikan_terakhir = input_biodata_pengguna()

    subjudul("Data Pekerjaan", "💼")
    id_karyawan = input_id_karyawan_baru(sistem)
    jabatan = input_tidak_kosong("Masukkan Jabatan        : ")
    departemen = input_tidak_kosong("Masukkan Departemen     : ")
    gaji_pokok = input_angka("Masukkan Gaji Pokok     : ")

    if jenis == "Karyawan Tetap":
        tunjangan = input_angka("Masukkan Tunjangan      : ")
        karyawan = KaryawanTetap(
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
    elif jenis == "Karyawan Kontrak":
        lama_kontrak = input_angka("Masukkan Lama Kontrak   : ")
        karyawan = KaryawanKontrak(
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
        )
    else:
        tunjangan = input_angka("Masukkan Tunjangan      : ")
        bonus = input_angka("Masukkan Bonus          : ")
        karyawan = Manajer(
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
        )

    sistem.tambah_karyawan(karyawan)

    pesan_sukses("Karyawan berhasil ditambahkan dan otomatis dapat login ke aplikasi.")
    kartu_mulai("AKUN LOGIN KARYAWAN BARU")
    baris_data("Username", username)
    baris_data("Password", password)
    baris_data("Role", karyawan.role)
    kartu_akhir()
    pesan_info("Catat username dan password ini untuk digunakan saat login.")
    tekan_enter()


def lihat_daftar_karyawan(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Daftar Karyawan", "📋")
    sistem.tampilkan_daftar_karyawan()
    tekan_enter()


def cari_karyawan(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Cari Karyawan", "🔍")
    kata_kunci = input_tidak_kosong("Masukkan ID/Username karyawan: ")
    karyawan = sistem.cari_karyawan(kata_kunci)

    if karyawan is None:
        pesan_error("Data karyawan tidak ditemukan.")
    else:
        pesan_sukses("Data karyawan ditemukan.")
        karyawan.tampilkan_data_karyawan()

    tekan_enter()


def ubah_data_karyawan(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Ubah Data Karyawan", "✏")

    kata_kunci = input_tidak_kosong("Masukkan ID/Username karyawan: ")
    karyawan = sistem.cari_karyawan(kata_kunci)

    if karyawan is None:
        pesan_error("Data karyawan tidak ditemukan.")
        tekan_enter()
        return

    subjudul("Data Lama")
    karyawan.tampilkan_data_karyawan()
    pesan_info("Kosongkan input jika tidak ingin mengubah data tersebut.")

    password_baru = input("Password baru           : ").strip()
    nama_baru = input("Nama lengkap baru       : ").strip()
    tempat_lahir_baru = input("Tempat lahir baru       : ").strip()
    tanggal_lahir_baru = input("Tanggal lahir baru      : ").strip()
    jenis_kelamin_baru = input("Jenis kelamin baru      : ").strip()
    agama_baru = input("Agama baru              : ").strip()
    pendidikan_baru = input("Pendidikan terakhir baru: ").strip()
    jabatan_baru = input("Jabatan baru            : ").strip()
    departemen_baru = input("Departemen baru         : ").strip()
    gaji_pokok_baru = input("Gaji pokok baru         : ").replace(".", "").replace(",", "").strip()

    if password_baru:
        karyawan.password = password_baru
    if nama_baru:
        karyawan.nama = nama_baru
    if tempat_lahir_baru:
        karyawan.tempat_lahir = tempat_lahir_baru
    if tanggal_lahir_baru:
        karyawan.tanggal_lahir = tanggal_lahir_baru
    if jenis_kelamin_baru:
        karyawan.jenis_kelamin = jenis_kelamin_baru
    if agama_baru:
        karyawan.agama = agama_baru
    if pendidikan_baru:
        karyawan.pendidikan_terakhir = pendidikan_baru
    if jabatan_baru:
        karyawan.jabatan = jabatan_baru
    if departemen_baru:
        karyawan.departemen = departemen_baru
    if gaji_pokok_baru:
        try:
            nilai = int(gaji_pokok_baru)
            if nilai >= 0:
                karyawan.gaji_pokok = nilai
            else:
                pesan_error("Gaji pokok tidak boleh negatif, tidak diubah.")
        except ValueError:
            pesan_error("Gaji pokok tidak valid, tidak diubah.")

    if isinstance(karyawan, Manajer):
        tunjangan_baru = input("Tunjangan baru          : ").replace(".", "").replace(",", "").strip()
        bonus_baru = input("Bonus baru              : ").replace(".", "").replace(",", "").strip()

        if tunjangan_baru:
            try:
                nilai = int(tunjangan_baru)
                if nilai >= 0:
                    karyawan.tunjangan = nilai
            except ValueError:
                pesan_error("Tunjangan tidak valid, tidak diubah.")

        if bonus_baru:
            try:
                nilai = int(bonus_baru)
                if nilai >= 0:
                    karyawan.bonus = nilai
            except ValueError:
                pesan_error("Bonus tidak valid, tidak diubah.")

    elif isinstance(karyawan, KaryawanTetap):
        tunjangan_baru = input("Tunjangan baru          : ").replace(".", "").replace(",", "").strip()

        if tunjangan_baru:
            try:
                nilai = int(tunjangan_baru)
                if nilai >= 0:
                    karyawan.tunjangan = nilai
            except ValueError:
                pesan_error("Tunjangan tidak valid, tidak diubah.")

    elif isinstance(karyawan, KaryawanKontrak):
        kontrak_baru = input("Lama kontrak baru       : ").strip()

        if kontrak_baru:
            try:
                nilai = int(kontrak_baru)
                if nilai >= 0:
                    karyawan.lama_kontrak = nilai
            except ValueError:
                pesan_error("Lama kontrak tidak valid, tidak diubah.")

    sistem.simpan_pengguna()
    pesan_sukses("Data karyawan berhasil diperbarui.")
    tekan_enter()


def hapus_karyawan(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Hapus Karyawan", "🗑")

    kata_kunci = input_tidak_kosong("Masukkan ID/Username karyawan: ")
    karyawan = sistem.cari_karyawan(kata_kunci)

    if karyawan is None:
        pesan_error("Data karyawan tidak ditemukan.")
        tekan_enter()
        return

    subjudul("Data yang Akan Dihapus")
    karyawan.tampilkan_data_karyawan()

    if konfirmasi("Yakin ingin menghapus karyawan ini beserta riwayat absensinya?"):
        sistem.hapus_karyawan(kata_kunci)
        pesan_sukses("Karyawan berhasil dihapus.")
    else:
        pesan_info("Penghapusan dibatalkan.")

    tekan_enter()


def laporan_total_gaji(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Laporan Total Gaji", "💰")
    sistem.tampilkan_laporan_gaji()
    tekan_enter()


def absen_masuk(sistem, pengguna):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Absen Masuk", "🕗")

    berhasil, pesan = sistem.absen_masuk(pengguna)
    if berhasil:
        pesan_sukses(pesan)
    else:
        pesan_error(pesan)
    tekan_enter()


def absen_pulang(sistem, pengguna):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Absen Pulang", "🕔")

    berhasil, pesan = sistem.absen_pulang(pengguna)
    if berhasil:
        pesan_sukses(pesan)
    else:
        pesan_error(pesan)
    tekan_enter()


def riwayat_absensi_saya(sistem, pengguna):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Riwayat Absensi Saya", "📋")
    sistem.tampilkan_riwayat_absensi_karyawan(pengguna)
    tekan_enter()


def lihat_daftar_absensi(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Daftar Absensi Karyawan", "📋")
    sistem.tampilkan_semua_absensi()
    tekan_enter()


def rekap_absensi(sistem):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Rekap Absensi", "📊")
    sistem.tampilkan_rekap_absensi()
    tekan_enter()


def lihat_profil_saya(pengguna):
    bersihkan_layar()
    judul_aplikasi()
    judul_halaman("Profil Saya", "👤")
    pengguna.tampilkan_profil()
    tekan_enter()


def menu_admin(sistem, pengguna):
    menu = pengguna.daftar_menu()

    while True:
        bersihkan_layar()
        judul_aplikasi()
        pengguna.tampilkan_profil()
        tampilkan_menu(pengguna.role, menu)

        pilihan = input(f"{Warna.CYAN}Pilih menu [1-10]: {Warna.RESET}").strip()

        if pilihan == "1":
            tambah_karyawan(sistem)
        elif pilihan == "2":
            lihat_daftar_karyawan(sistem)
        elif pilihan == "3":
            cari_karyawan(sistem)
        elif pilihan == "4":
            ubah_data_karyawan(sistem)
        elif pilihan == "5":
            hapus_karyawan(sistem)
        elif pilihan == "6":
            laporan_total_gaji(sistem)
        elif pilihan == "7":
            lihat_daftar_absensi(sistem)
        elif pilihan == "8":
            rekap_absensi(sistem)
        elif pilihan == "9":
            lihat_profil_saya(pengguna)
        elif pilihan == "10":
            pesan_info("Logout dari akun Admin HRD.")
            tekan_enter()
            break
        else:
            pesan_error("Pilihan tidak valid!")
            tekan_enter()


def menu_manajer(sistem, pengguna):
    daftar_menu = [
        "Absen Masuk",
        "Absen Pulang",
        "Riwayat Absensi Saya",
        "Lihat Daftar Karyawan",
        "Cari Karyawan",
        "Laporan Total Gaji",
        "Lihat Daftar Absensi",
        "Rekap Absensi",
        "Lihat Profil Saya",
        "Logout",
    ]

    while True:
        bersihkan_layar()
        judul_aplikasi()
        pengguna.tampilkan_profil()
        tampilkan_menu(pengguna.role, daftar_menu)

        pilihan = input(f"{Warna.CYAN}Pilih menu [1-10]: {Warna.RESET}").strip()

        if pilihan == "1":
            absen_masuk(sistem, pengguna)
        elif pilihan == "2":
            absen_pulang(sistem, pengguna)
        elif pilihan == "3":
            riwayat_absensi_saya(sistem, pengguna)
        elif pilihan == "4":
            lihat_daftar_karyawan(sistem)
        elif pilihan == "5":
            cari_karyawan(sistem)
        elif pilihan == "6":
            laporan_total_gaji(sistem)
        elif pilihan == "7":
            lihat_daftar_absensi(sistem)
        elif pilihan == "8":
            rekap_absensi(sistem)
        elif pilihan == "9":
            lihat_profil_saya(pengguna)
        elif pilihan == "10":
            pesan_info("Logout dari akun Manajer.")
            tekan_enter()
            break
        else:
            pesan_error("Pilihan tidak valid!")
            tekan_enter()


def menu_karyawan(sistem, pengguna):
    daftar_menu = [
        "Absen Masuk",
        "Absen Pulang",
        "Riwayat Absensi Saya",
        "Lihat Profil Saya",
        "Logout",
    ]

    while True:
        bersihkan_layar()
        judul_aplikasi()
        pengguna.tampilkan_profil()
        tampilkan_menu(pengguna.role, daftar_menu)

        pilihan = input(f"{Warna.CYAN}Pilih menu [1-5]: {Warna.RESET}").strip()

        if pilihan == "1":
            absen_masuk(sistem, pengguna)
        elif pilihan == "2":
            absen_pulang(sistem, pengguna)
        elif pilihan == "3":
            riwayat_absensi_saya(sistem, pengguna)
        elif pilihan == "4":
            lihat_profil_saya(pengguna)
        elif pilihan == "5":
            pesan_info("Logout dari akun Karyawan.")
            tekan_enter()
            break
        else:
            pesan_error("Pilihan tidak valid!")
            tekan_enter()


def jalankan_menu(sistem, pengguna):
    if isinstance(pengguna, AdminHRD):
        menu_admin(sistem, pengguna)
    elif isinstance(pengguna, Manajer):
        menu_manajer(sistem, pengguna)
    elif isinstance(pengguna, Karyawan):
        menu_karyawan(sistem, pengguna)


def main():
    sistem = SistemHRD()

    bersihkan_layar()
    judul_aplikasi()
    loading("Mempersiapkan sistem")

    while True:
        pengguna = proses_login(sistem)

        if pengguna is None:
            break

        jalankan_menu(sistem, pengguna)

        if not konfirmasi("Apakah ingin login dengan akun lain?"):
            bersihkan_layar()
            judul_aplikasi()
            pesan_sukses("Terima kasih sudah menggunakan aplikasi ini.")
            break


if __name__ == "__main__":
    main()
