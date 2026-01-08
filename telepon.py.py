def baca_data():
    kontak = []
    try:
        with open("data.txt", "r") as file:
            for baris in file:
                baris = baris.strip()
                if baris != "":
                    data = baris.split(",")
                    kontak.append(data)
    except FileNotFoundError:
        pass
    return kontak


def simpan_data(kontak):
    with open("data.txt", "w") as file:
        for k in kontak:
            file.write(k[0] + "," + k[1] + "\n")


def tambah_kontak(kontak):
    nama = input("Masukkan nama: ")
    nomor = input("Masukkan nomor telepon: ")
    kontak.append([nama, nomor])
    simpan_data(kontak)
    print("Kontak berhasil ditambahkan.")


def tampilkan_kontak(kontak):
    if len(kontak) == 0:
        print("Data kontak kosong.")
    else:
        for k in kontak:
            print("Nama:", k[0], "- Nomor:", k[1])


def cari_kontak(kontak):
    nama_cari = input("Masukkan nama yang dicari: ")
    ditemukan = False
    for k in kontak:
        if k[0].lower() == nama_cari.lower():
            print("Nama:", k[0], "- Nomor:", k[1])
            ditemukan = True
    if not ditemukan:
        print("Kontak tidak ditemukan.")


def hapus_kontak(kontak):
    nama_hapus = input("Masukkan nama yang akan dihapus: ")
    kontak_baru = []
    ditemukan = False
    for k in kontak:
        if k[0].lower() != nama_hapus.lower():
            kontak_baru.append(k)
        else:
            ditemukan = True
    if ditemukan:
        simpan_data(kontak_baru)
        print("Kontak berhasil dihapus.")
    else:
        print("Kontak tidak ditemukan.")
    return kontak_baru


def menu():
    print("Menu Buku Telepon")
    print("1. Tambah Kontak")
    print("2. Lihat Semua Kontak")
    print("3. Cari Kontak")
    print("4. Hapus Kontak")
    print("5. Keluar")


kontak = baca_data()
pilihan = 0

while pilihan != 5:
    menu()
    pilihan = int(input("Pilih menu: "))

    if pilihan == 1:
        tambah_kontak(kontak)
    elif pilihan == 2:
        tampilkan_kontak(kontak)
    elif pilihan == 3:
        cari_kontak(kontak)
    elif pilihan == 4:
        kontak = hapus_kontak(kontak)
    elif pilihan == 5:
        print("Program selesai.")
    else:
        print("Pilihan tidak valid.")
