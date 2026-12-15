from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base import BasePage


class SongPage(BasePage):
    PATH = "workshop/01.html"
    LANGUAGE = (By.ID, "lang")

    def press_syllables(self, *syllables: str) -> "SongPage":
        for syllable in syllables:
            self.click((By.CLASS_NAME, syllable))
        return self

    def choose_language(self, language: str) -> str:
        """Wybiera język i zwraca tekst alertu (adres zadania 2)."""
        Select(self.visible(self.LANGUAGE)).select_by_visible_text(language)
        alert = self.wait.until(EC.alert_is_present())
        text = alert.text
        alert.accept()
        return text


class KitchenPage(BasePage):
    PATH = "workshop/2223.html"
    RECIPE = (By.ID, "recipe")
    DONE = "Gotowe!"

    FAILED = "Porażka!"

    HEAT = {  # krok -> radio z temperaturą, po wartości, a nie po pozycji w DOM
        "Gotuj na wolnym ogniu": (By.CSS_SELECTOR, "#heating-control input[name='heat'][value='low']"),
        "Gotuj na dużym ogniu": (By.CSS_SELECTOR, "#heating-control input[name='heat'][value='high']"),
    }
    INGREDIENTS = {  # krok -> id składnika
        "Wrzuć ziemniaka": "potato",
        "Wrzuć marchewkę": "carrot",
        "Wrzuć sałatę": "lettuce",
        "Wrzuć mięso": "meat",
    }

    def current_step(self) -> str:
        self.wait.until(lambda d: d.find_element(*self.RECIPE).text != "")
        return self.text_of(self.RECIPE)

    def do_step(self, step: str) -> None:
        if step in self.HEAT:
            radio = self.wait.until(EC.element_to_be_clickable(self.HEAT[step]))
            # Radio wysyła "change" tylko przy zmianie wartości. Gdy ta temperatura jest już
            # ustawiona, klik nic nie zrobi i test czekałby do timeoutu, więc padamy od razu.
            if radio.is_selected():
                raise AssertionError(f"Krok {step!r}: ta temperatura jest już ustawiona, "
                                     "strona nie zauważy ponownego wyboru")
            radio.click()
        elif step in self.INGREDIENTS:
            element = self.visible((By.ID, self.INGREDIENTS[step]))
            ActionChains(self.driver).double_click(element).perform()
        else:
            raise AssertionError(f"Nieznany krok przepisu: {step!r}")
        # Czekamy, aż strona przejdzie do następnego kroku, zamiast od razu czytać tekst.
        # Założenie: dwa kolejne kroki nie mają identycznego tekstu.
        self.wait.until(lambda d: d.find_element(*self.RECIPE).text != step)

    def cook(self, max_steps: int = 20) -> str:
        for _ in range(max_steps):
            step = self.current_step()
            if step == self.DONE:
                return step
            if step == self.FAILED:
                raise AssertionError("Strona zgłosiła pomyłkę w przepisie (Porażka!)")
            self.do_step(step)
        raise AssertionError(f"Przepis nie skończył się po {max_steps} krokach")
