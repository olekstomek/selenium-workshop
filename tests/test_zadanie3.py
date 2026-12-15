"""Zadanie 3.

Korzystając z wyszukiwarki noclegów, znajdź nocleg na Manhattanie
na 5 nocy w najniższej dostępnej półce cenowej.

https://selenium-python.readthedocs.io/waits.html
"""
from datetime import timedelta

from pages.booking import SearchForm
from tests.dates import next_weekday


def test_cheapest_accommodation_on_manhattan(driver, base_url):
    check_in = next_weekday(0)
    results = (SearchForm(driver, base_url).open()
               .destination("Manhattan, Nowy Jork")
               .dates(check_in, check_in + timedelta(days=5))
               .search()
               .sort_by_lowest_price())

    prices = results.prices()
    assert prices, "Brak wyników wyszukiwania"
    assert prices == sorted(prices), f"Wyniki nie są posortowane po cenie: {prices}"
    assert results.hotel_names()[0] == "Harlem Hostel"
