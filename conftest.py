import functools
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from selenium import webdriver

SITE_DIR = Path(__file__).parent / "site"


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def base_url():
    """Lokalny serwer HTTP z atrapami stron z katalogu site/.

    scope="session" działa jak singleton w Springu: jeden serwer na cały przebieg testów,
    na losowym wolnym porcie (port 0), więc nic nie koliduje z innymi usługami.
    """
    handler = functools.partial(_QuietHandler, directory=str(SITE_DIR))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}/"
    server.shutdown()
    server.server_close()


@pytest.fixture
def driver():
    """Odpowiednik @BeforeEach/@AfterEach: każdy test dostaje świeżą przeglądarkę,
    a kod po `yield` wykona się zawsze, także gdy test padnie (jak try-with-resources).

    HEADLESS=0 pytest  ->  widać okno przeglądarki.
    """
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    if os.getenv("CI") or getattr(os, "geteuid", lambda: 1)() == 0:
        options.add_argument("--no-sandbox")  # kontenery/CI często działają jako root
    options.add_argument("--window-size=1400,1000")
    drv = webdriver.Chrome(options=options)  # bez ścieżki do chromedriver: robi to Selenium Manager
    yield drv
    drv.quit()
