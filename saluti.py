"""Piccolo modulo di esempio per la mia prima PR."""


def saluta(nome):
    """Restituisce un saluto personalizzato."""
    return f"Ciao, {nome}!"


def somma(a, b):
    """Restituisce la somma di due numeri."""
    return a + b


if __name__ == "__main__":
    print(saluta("mondo"))
    print(f"2 + 3 = {somma(2, 3)}")
