"""Test per il modulo saluti."""

from saluti import saluta, somma


def test_saluta():
    assert saluta("mondo") == "Ciao, mondo!"


def test_saluta_nome_diverso():
    assert saluta("Matteo") == "Ciao, Matteo!"


def test_somma():
    assert somma(2, 3) == 5


def test_somma_numeri_negativi():
    assert somma(-1, -4) == -5
