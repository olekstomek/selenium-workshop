"""Zadanie 2 (adres poznasz, rozwiązując zadanie 1).

Przyrządź posiłek według przepisu. W polu o id = recipe pojawiają się kolejne kroki.
Każda pomyłka oznacza porażkę.

Do dyspozycji: temperatura (radio, reaguje na click()) i składniki, które można
przeciągać do garnka albo kliknąć dwukrotnie.

Strona celowo zmienia krok z opóźnieniem: kod, który czyta tekst od razu po kliknięciu,
powtórzy krok i przegra.

https://selenium-python.readthedocs.io/navigating.html#drag-and-drop
https://selenium-python.readthedocs.io/locating-elements.html
"""
from pages.workshop import KitchenPage


def test_recipe_is_cooked(driver, base_url):
    assert KitchenPage(driver, base_url).open().cook() == KitchenPage.DONE
