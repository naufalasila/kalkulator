# Kalkulator Sederhana

jadi nanti kalkulator sederhana yang kubuat dari python ini, dimulai dari penjumlahan dua angka, baru sambil belajar juga untuk mencatat setiap perubahan proyek pakai git

Dibuat oleh: Naufal Asila


## Cara menjalankan

```powershell
python kalkulator.py
```

## Penulis

Identitas penulis proyek tercantum pada baris `Dibuat oleh` di atas.

## Operasi yang tersedia

| Operasi | Contoh pemanggilan | Hasil |
|---|---|---|
| Tambah | `tambah(2, 3)` | `5` |
| Kurang | `kurang(7, 4)` | `3` |
| Kali | `kali(3, 4)` | `12` |
| Bagi | `bagi(9, 3)` | `3.0` |
| Maksimum | `maksimum(8, 5)` | `8` |
| Pangkat | `pangkat(2, 3)` | `8` |
| Modulus (sisa bagi) | `modulus(17, 5)` | `2` |
| Akar kuadrat | `akar(16)` | `4.0` |

Pembagian dan modulus dengan pembagi nol, serta akar bilangan negatif,
menghasilkan pesan kesalahan, bukan angka.
Contohnya, `python -c "from kalkulator import akar; print(akar(-1))"`
menampilkan `Error: akar bilangan negatif`.
