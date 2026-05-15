import os
import time
import shutil


class Warna:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    CYAN = "\033[96m"
    HIJAU = "\033[92m"
    KUNING = "\033[93m"
    MERAH = "\033[91m"
    BIRU = "\033[94m"
    UNGU = "\033[95m"
    PUTIH = "\033[97m"


LEBAR_DEFAULT = 74


def lebar_layar():
    """Mengambil lebar terminal agar tampilan tidak pecah saat panel VS Code sempit."""
    kolom = shutil.get_terminal_size((LEBAR_DEFAULT, 20)).columns
    return max(58, min(LEBAR_DEFAULT, kolom - 4))


def bersihkan_layar():
    if os.name == "nt":
        os.system("cls")
    elif os.environ.get("TERM"):
        os.system("clear")


def _bersihkan_ansi(teks):
    hasil = ""
    skip = False
    for karakter in str(teks):
        if karakter == "\033":
            skip = True
            continue
        if skip and karakter == "m":
            skip = False
            continue
        if not skip:
            hasil += karakter
    return hasil


def _potong(teks, panjang):
    teks = str(teks)
    bersih = _bersihkan_ansi(teks)
    if len(bersih) <= panjang:
        return teks
    return bersih[: max(0, panjang - 3)] + "..."


def garis(panjang=None):
    print("-" * (panjang or lebar_layar()))


def garis_tebal(panjang=None):
    print("=" * (panjang or lebar_layar()))


def tengah(teks, lebar=None):
    return str(teks).center(lebar or lebar_layar())


def cetak_tengah(teks, warna=""):
    print(f"{warna}{tengah(teks)}{Warna.RESET if warna else ''}")


def loading(teks="Memuat"):
    print()
    total = 20
    for i in range(1, total + 1):
        bar = "#" * i + "-" * (total - i)
        persen = int(i / total * 100)
        print(f"\r{Warna.CYAN}{teks:<22}{Warna.RESET} [{bar}] {persen:3d}%", end="", flush=True)
        time.sleep(0.01)
    print("\n")


def judul_aplikasi():
    lebar = lebar_layar()
    garis_tebal(lebar)
    print(f"{Warna.CYAN}{Warna.BOLD}")
    logo = [
        r"  _____   _____   __  __       _       _  __ ",
        r" / ____| |_   _| |  \/  |     / \     | |/ / ",
        r" \___ \    | |   | |\/| |    / _ \    | ' /  ",
        r" ____) |  _| |_  | |  | |   / ___ \   | . \  ",
        r"|_____/  |_____| |_|  |_|  /_/   \_\  |_|\_\ ",
    ]
    for baris in logo:
        print(tengah(baris.rstrip(), lebar))
    print(Warna.RESET, end="")
    cetak_tengah("SISTEM INFORMASI MANAJEMEN KARYAWAN", Warna.BOLD + Warna.PUTIH)
    garis_tebal(lebar)


def judul_halaman(teks, ikon=""):
    print()
    garis_tebal()
    judul = f"{ikon} {teks}" if ikon else teks
    cetak_tengah(judul.upper(), Warna.BOLD + Warna.BIRU)
    garis_tebal()


def subjudul(teks, ikon=""):
    print()
    judul = f"{ikon} {teks}" if ikon else teks
    print(f"{Warna.BOLD}{judul}{Warna.RESET}")
    garis()


def tampilkan_menu(role, daftar_menu):
    print()
    garis_tebal()
    cetak_tengah(f"MENU {role.upper()}", Warna.BOLD + Warna.KUNING)
    garis_tebal()
    for nomor, menu in enumerate(daftar_menu, start=1):
        print(f"  {nomor:>2}. {menu}")
    garis_tebal()


def kartu_mulai(judul=None):
    print()
    garis()
    if judul:
        print(f"{Warna.BOLD}{judul}{Warna.RESET}")
        garis()


def kartu_akhir():
    garis()


def baris_data(label, nilai, ikon=""):
    lebar = lebar_layar()
    label = f"{ikon} {label}" if ikon else label
    label = _potong(label, 24)
    nilai = _potong(nilai, max(18, lebar - 31))
    print(f"{label:<24} : {nilai}")


def kartu_pesan(judul, pesan, warna=Warna.CYAN):
    kartu_mulai(judul)
    print(f"{warna}{_potong(pesan, lebar_layar())}{Warna.RESET}")
    kartu_akhir()


def pesan_sukses(pesan):
    print(f"\n{Warna.HIJAU}[OK] {pesan}{Warna.RESET}")


def pesan_error(pesan):
    print(f"\n{Warna.MERAH}[ERROR] {pesan}{Warna.RESET}")


def pesan_info(pesan):
    print(f"\n{Warna.BIRU}[INFO] {pesan}{Warna.RESET}")


def pesan_peringatan(pesan):
    print(f"\n{Warna.KUNING}[PERINGATAN] {pesan}{Warna.RESET}")


def input_tidak_kosong(pesan):
    while True:
        data = input(f"{Warna.CYAN}{pesan}{Warna.RESET}").strip()
        if data == "":
            pesan_error("Input tidak boleh kosong!")
        else:
            return data


def input_angka(pesan):
    while True:
        data = input(f"{Warna.CYAN}{pesan}{Warna.RESET}").replace(".", "").replace(",", "").strip()

        if data == "":
            pesan_error("Input angka tidak boleh kosong!")
            continue

        try:
            angka = int(data)
            if angka < 0:
                pesan_error("Angka tidak boleh negatif!")
            else:
                return angka
        except ValueError:
            pesan_error("Masukkan angka yang benar. Contoh: 4000000")


def pilih_opsi(pesan, daftar_opsi):
    while True:
        print()
        for nomor, opsi in enumerate(daftar_opsi, start=1):
            print(f"  {Warna.KUNING}{nomor:>2}{Warna.RESET}. {opsi}")

        pilihan = input(f"{Warna.CYAN}{pesan}{Warna.RESET}").strip()

        if pilihan.isdigit():
            pilihan = int(pilihan)
            if 1 <= pilihan <= len(daftar_opsi):
                return daftar_opsi[pilihan - 1]

        pesan_error("Pilihan tidak valid!")


def tekan_enter():
    input(f"\n{Warna.DIM}Tekan ENTER untuk melanjutkan...{Warna.RESET}")


def konfirmasi(pesan):
    while True:
        jawaban = input(f"{Warna.KUNING}{pesan} [y/n]: {Warna.RESET}").strip().lower()
        if jawaban == "y":
            return True
        if jawaban == "n":
            return False
        pesan_error("Pilih y atau n!")
