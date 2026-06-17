import pytest
from stats import moyenne, maximum, minimun


def test_moyenne_basique():
    assert moyenne([1, 2, 3]) == 2.0


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])


def test_maximum_basique():
    assert maximum([4, 8, 15, 16, 23, 42]) == 42


def test_maximum_liste_vide():
    with pytest.raises(ValueError):
        maximum([])


def test_minimun_basique():
    assert minimun([4, 8, 15, 16, 23, 42]) == 4
