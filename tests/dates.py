from datetime import date, timedelta


def next_weekday(weekday: int, weeks_ahead: int = 4) -> date:
    """Najbliższy dzień tygodnia (0 = pn, 5 = sob) za ok. `weeks_ahead` tygodni.

    Daty względne zamiast "6-11 stycznia 2019", które po roku są przeszłością.
    """
    start = date.today() + timedelta(weeks=weeks_ahead)
    return start + timedelta(days=(weekday - start.weekday()) % 7)
