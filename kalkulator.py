# Modul utilitas mengubah angka, operator, dan hasil menjadi satu baris teks untuk ditampilkan.
from utilitas import format_hasil


def tambah(a, b):
    return a+b

if __name__ == "__main__":
    print(format_hasil("+", 2, 3, tambah(2, 3)))
# Blok ini menjalankan contoh saat file dibuka sebagai program, bukan ketika modul diimpor.
