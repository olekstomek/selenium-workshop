"""Zadanie 1.

Wciśnij przyciski z sylabami tytułu popularnej piosenki w odpowiedniej kolejności
i z rozwijanego menu wybierz język, w jakim piosenka jest napisana.

Podpowiedź: pole wyboru to HTML-owy select:
https://selenium-python.readthedocs.io/navigating.html#filling-in-forms
"""
from pages.workshop import KitchenPage, SongPage


def test_song_reveals_next_exercise_url(driver, base_url):
    next_url = (SongPage(driver, base_url).open()
                .press_syllables("de", "spa", "ci", "to")
                .choose_language("hiszpański"))

    assert next_url == KitchenPage(driver, base_url).url


def test_wrong_language_does_not_reveal_url(driver, base_url):
    answer = (SongPage(driver, base_url).open()
              .press_syllables("de", "spa", "ci", "to")
              .choose_language("włoski"))

    assert answer == "Niestety, spróbuj jeszcze raz"
