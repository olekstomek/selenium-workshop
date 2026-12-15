"""Zadanie 4.

Zrefaktoryzuj zadanie 3 i utwórz Page Objects dla:
- formularza wyszukiwania (wpisz miejsce, wybierz przedział dat),
- filtrów przedziału cenowego na stronie wyników,
- filtrów liczby gwiazdek na stronie wyników.

Korzystając z gotowych komponentów, napisz dwa scenariusze testowe:
- sprawdzający dostępność obiektów o 3 gwiazdkach (oryginalnie: w marcu),
- sprawdzający, że w weekend na Manhattanie nie ma więcej niż 10 dostępnych ofert
  w najniższym przedziale cenowym.

https://selenium-python.readthedocs.io/page-objects.html
"""
from datetime import timedelta

from pages.booking import ResultsPage, SearchForm
from tests.dates import next_weekday

PLACE = "Manhattan, Nowy Jork"


def test_three_star_hotels_are_available(driver, base_url):
    check_in = next_weekday(4, weeks_ahead=12)  # piątek za ok. 3 miesiące
    results = (SearchForm(driver, base_url).open()
               .destination(PLACE)
               .dates(check_in, check_in + timedelta(days=2))
               .search()
               .stars.select(3))

    assert results.results_count() > 0, "Brak obiektów 3-gwiazdkowych"


def test_at_most_10_offers_in_lowest_price_range_on_weekend(driver, base_url):
    saturday = next_weekday(5)
    results = (ResultsPage(driver, base_url)
               .open_for(PLACE, saturday, saturday + timedelta(days=1))
               .price.lowest())

    offers = results.results_count()
    assert offers <= 10, f"Oczekiwano najwyżej 10 ofert, jest {offers}"
