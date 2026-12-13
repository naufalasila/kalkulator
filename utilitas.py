"""Pemformatan hasil dan operasi pangkat untuk kalkulator."""

def format_hasil(operasi, a, b, hasil):
    return f'{a} {operasi} {b} = {hasil}'


def pangkat(a, b):
    return a ** b


def modulus(a, b):
    return a % b
