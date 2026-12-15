"""Page Objects dla atrapy wyszukiwarki noclegów (site/booking/).

Test mówi językiem domeny ("wybierz 3 gwiazdki"), a lokatory żyją tylko tutaj.
Analogia: Page Object jest dla UI tym, czym repozytorium dla bazy danych.
"""
import re
from datetime import date
from urllib.parse import urlencode

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base import BasePage


class SearchForm(BasePage):
    PATH = "booking/index.html"
    DESTINATION = (By.NAME, "ss")
    DATES = (By.CSS_SELECTOR, "[data-testid='searchbox-dates-container']")
    NEXT_MONTH = (By.CSS_SELECTOR, "[aria-label='Następny miesiąc']")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")

    def destination(self, place: str) -> "SearchForm":
        field = self.visible(self.DESTINATION)
        field.clear()
        field.send_keys(place)
        return self

    def dates(self, check_in: date, check_out: date) -> "SearchForm":
        # dzień po atrybucie z datą, a nie po pozycji w tabeli (tr:nth-child(3) > td:nth-child(5))
        self.click(self.DATES)
        for day in (check_in, check_out):
            self.click(self._show_month_of(day))
        return self

    def _show_month_of(self, day: date, max_clicks: int = 24):
        cell = (By.CSS_SELECTOR, f"td[data-date='{day.isoformat()}']")
        for _ in range(max_clicks):
            if self.driver.find_elements(*cell):
                return cell
            self.click(self.NEXT_MONTH)
        raise AssertionError(f"Nie znaleziono {day} w kalendarzu po {max_clicks} miesiącach")

    def search(self) -> "ResultsPage":
        self.click(self.SUBMIT)
        # Najpierw upewniamy się, że jesteśmy już na stronie wyników. Inaczej wait_loaded()
        # mógłby przejść od razu na starej stronie, gdzie w ogóle nie ma ".loading".
        self.wait.until(EC.url_contains(ResultsPage.PATH))
        return ResultsPage(self.driver, self.base_url).wait_loaded()


class ResultsPage(BasePage):
    PATH = "booking/searchresults.html"
    HEADER = (By.CSS_SELECTOR, "[data-testid='results-header']")
    CARD = (By.CSS_SELECTOR, "[data-testid='property-card']")
    RESULTS_CONTENT = (By.CSS_SELECTOR, "#results > *")
    LOADING = (By.CSS_SELECTOR, "#results .loading")
    SORT_BY_PRICE = (By.CSS_SELECTOR, "[data-testid='sort-price']")

    def open_for(self, place: str, check_in: date, check_out: date) -> "ResultsPage":
        """Skrót: wyniki przez URL zamiast klikania formularza.

        Przydatne, gdy testujemy filtry, a nie formularz. Jak w testach backendu:
        nie przechodzisz przez całe UI, żeby sprawdzić jeden endpoint.
        """
        query = urlencode({"ss": place, "checkin": check_in.isoformat(), "checkout": check_out.isoformat()})
        self.driver.get(f"{self.url}?{query}")
        return self.wait_loaded()

    def wait_loaded(self) -> "ResultsPage":
        self.wait.until(EC.invisibility_of_element_located(self.LOADING))
        return self

    @property
    def stars(self) -> "StarFilter":
        return StarFilter(self)

    @property
    def price(self) -> "PriceFilter":
        return PriceFilter(self)

    def sort_by_lowest_price(self) -> "ResultsPage":
        return self._reload_with(self.SORT_BY_PRICE)

    def results_count(self) -> int:
        """Liczba z nagłówka ("Manhattan: 12 obiektów znaleziono"); 0 gdy brak wyników."""
        match = re.search(r"(\d+) obiektów", self.text_of(self.HEADER))
        return int(match.group(1)) if match else 0

    def offers_on_page(self) -> int:
        return len(self.driver.find_elements(*self.CARD))

    def hotel_names(self) -> list[str]:
        return [card.find_element(By.CSS_SELECTOR, "[data-testid='title']").text
                for card in self.driver.find_elements(*self.CARD)]

    def prices(self) -> list[int]:
        return [int(el.get_attribute("data-price"))
                for el in self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='price']")]

    def _reload_with(self, locator) -> "ResultsPage":
        """Klik (filtr/sortowanie) i czekanie, aż stara lista zniknie, a nowa się załaduje.

        Bez staleness_of policzylibyśmy wyniki sprzed filtra. Patrzymy na dowolny element
        listy (kartę albo napis "Ładowanie"), a nie na pierwszą kartę, bo lista po
        poprzednim filtrze może być pusta.
        """
        self.wait_loaded()
        old_content = self.driver.find_elements(*self.RESULTS_CONTENT)
        self.click(locator)
        if old_content:
            self.wait.until(EC.staleness_of(old_content[0]))
        else:
            # pusta lista: nie ma czego obserwować, więc czekamy, aż strona zacznie przeładowanie
            self.wait.until(EC.presence_of_element_located(self.LOADING))
        return self.wait_loaded()


class StarFilter:
    def __init__(self, results: ResultsPage):
        self.results = results

    def select(self, stars: int) -> ResultsPage:
        return self.results._reload_with(
            (By.CSS_SELECTOR, f"[data-filters-item='class:class={stars}'] input"))


class PriceFilter:
    LOWEST_RANGE = "0-400"  # id najniższego przedziału w atrapie (site/booking/hotels.js)

    def __init__(self, results: ResultsPage):
        self.results = results

    def select(self, range_id: str) -> ResultsPage:
        return self.results._reload_with(
            (By.CSS_SELECTOR, f"[data-filters-item='price:{range_id}'] input"))

    def lowest(self) -> ResultsPage:
        return self.select(self.LOWEST_RANGE)
