# Modul utilitas mengubah angka, operator, dan hasil menjadi satu baris teks untuk ditampilkan.
from utilitas import format_hasil, modulus, pangkat


def tambah(a, b):
    return a+b


def kurang(a, b):
    return a - b



def kali(a, b):
    return a * b



def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return round(a / b, 2)


def akar(a):
    if a < 0:
        return "Error: akar bilangan negatif"
    return a ** 0.5



def maksimum(a, b):
    return max(a, b)


if __name__ == "__main__":
    print("Kalkulator Praktikum Git")
    print(format_hasil("+", 2, 3, tambah(2, 3)))
    print(format_hasil("-", 7, 4, kurang(7, 4)))
    print(format_hasil("*", 3, 4, kali(3, 4)))
    print(format_hasil("/", 9, 3, bagi(9, 3)))
    print(format_hasil("maks", 8, 5, maksimum(8, 5)))
    print(format_hasil("^", 2, 3, pangkat(2, 3)))
    print(format_hasil("%", 17, 5, modulus(17, 5)))
    print("akar 16 =", akar(16))
# Blok ini menjalankan contoh saat file dibuka sebagai program, bukan ketika modul diimpor.
