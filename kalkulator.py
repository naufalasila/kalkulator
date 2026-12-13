from utilitas import format_hasil


def tambah(a, b):
    return a+b

if __name__ == "__main__":
    print(format_hasil("+", 2, 3, tambah(2, 3)))
