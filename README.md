# Warsztaty Selenium (Python Łódź, grudzień 2018), wersja odświeżona

Zadania z warsztatów automatyzacji testów w Selenium, przepisane na Selenium 4, pytest
i Page Objects. Strony, na których działały oryginalne zadania, już nie istnieją albo
się zmieniły, dlatego repo zawiera **własne atrapy stron** w katalogu `site/`.
Testy same uruchamiają lokalny serwer HTTP, więc nie zależą od żadnej zewnętrznej strony.

## Uruchomienie

Potrzebujesz Pythona 3.10+ i przeglądarki Chrome. Chromedriver **nie** jest potrzebny:
od Selenium 4.11 pobiera go Selenium Manager.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                           # headless
HEADLESS=0 pytest                # z widocznym oknem przeglądarki
```

Strony możesz też obejrzeć ręcznie: `python -m http.server -d site 8000`
i otwórz http://localhost:8000/.

## Struktura

| Ścieżka | Co zawiera |
| --- | --- |
| `site/workshop/01.html` | Zadanie 1: ułóż tytuł piosenki i wybierz język (select + alert) |
| `site/workshop/2223.html` | Zadanie 2: gotowanie według przepisu (radio, dwuklik, drag and drop) |
| `site/booking/` | Zadania 3 i 4: atrapa wyszukiwarki noclegów (kalendarz, wyniki, filtry, sortowanie) |
| `pages/` | Page Objects: cała wiedza o lokatorach jest tylko tutaj |
| `tests/` | Testy pytest, po jednym pliku na zadanie, z treścią zadania w docstringu |
| `conftest.py` | Fixture `base_url` (lokalny serwer) i `driver` (Chrome, zawsze zamykany) |

Atrapy celowo zachowują się jak prawdziwe strony: alert w zadaniu 1, kolejny krok przepisu
w zadaniu 2 i lista wyników po każdym filtrze pojawiają się z opóźnieniem.
Kod, który nie czeka jawnie (explicit wait), na nich nie przejdzie.

## Zasady, których pilnują te testy

- **Explicit waits zamiast `sleep`**: `WebDriverWait` + `expected_conditions`, w tym
  `staleness_of` po filtrowaniu, żeby nie liczyć wyników sprzed filtra.
- **Lokatory po znaczeniu, nie po pozycji**: `id`, `name`, `data-testid`, `data-date`
  zamiast ścieżek skopiowanych z DevTools.
- **Daty względne**: testy liczą daty od dzisiaj, więc nie zestarzeją się po roku.
- **Jedna przeglądarka na test**: fixture `driver` zamyka ją zawsze, także gdy test padnie.
- **Każdy scenariusz to osobny test** z własną asercją.

Materiały z warsztatów: `Automatyzacja_testow_Selenium.pdf`.
