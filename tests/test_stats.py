import pytest
from stats import moyenne, maximum, minimum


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


def test_minimum_basique():
    assert minimum([4, 8, 15, 16, 23, 42]) == 4
