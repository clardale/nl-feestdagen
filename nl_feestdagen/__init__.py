"""Nederlandse feestdagen en werkdagen, berekend (geen tabel om bij te houden)."""

from __future__ import annotations

import json
from datetime import date, timedelta

__all__ = ["pasen", "feestdagen", "is_feestdag", "werkdagen", "als_ics", "als_json"]


def pasen(jaar: int) -> date:
    """Eerste paasdag (Gregoriaans, Meeus/Jones/Butcher)."""
    a, b, c = jaar % 19, jaar // 100, jaar % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    ell = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * ell) // 451
    maand, dag = divmod(h + ell - 7 * m + 114, 31)
    return date(jaar, maand, dag + 1)


def feestdagen(jaar: int) -> list[tuple[str, date]]:
    """De algemeen erkende feestdagen, op datum. Zondagen (1e Paas- en Pinksterdag) staan erbij.

    Koningsdag is 27 april, en 26 april als de 27e een zondag is.
    """
    p = pasen(jaar)
    koning = date(jaar, 4, 27)
    if koning.weekday() == 6:
        koning = date(jaar, 4, 26)
    dagen = [
        ("Nieuwjaarsdag", date(jaar, 1, 1)),
        ("1e Paasdag", p),
        ("2e Paasdag", p + timedelta(days=1)),
        ("Koningsdag", koning),
        ("Hemelvaartsdag", p + timedelta(days=39)),
        ("1e Pinksterdag", p + timedelta(days=49)),
        ("2e Pinksterdag", p + timedelta(days=50)),
        ("1e Kerstdag", date(jaar, 12, 25)),
        ("2e Kerstdag", date(jaar, 12, 26)),
    ]
    return sorted(dagen, key=lambda x: x[1])


def is_feestdag(dag: date) -> bool:
    return any(d == dag for _, d in feestdagen(dag.year))


def werkdagen(jaar: int) -> int:
    """Maandag t/m vrijdag zonder feestdag. Goede Vrijdag en Bevrijdingsdag tellen als werkdag."""
    vrij = {d for _, d in feestdagen(jaar)}
    dag, n = date(jaar, 1, 1), 0
    while dag.year == jaar:
        n += dag.weekday() < 5 and dag not in vrij
        dag += timedelta(days=1)
    return n


def als_ics(jaren: range | tuple[int, ...]) -> str:
    """iCalendar-tekst met de feestdagen, om je op te abonneren."""
    regels = [
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//clardale//nl-feestdagen//NL",
        "CALSCALE:GREGORIAN", "X-WR-CALNAME:Feestdagen Nederland",
    ]  # fmt: skip
    for jaar in jaren:
        for naam, d in feestdagen(jaar):
            slug = naam.lower().replace(" ", "-")
            regels += [
                "BEGIN:VEVENT",
                f"UID:feestdag-{slug}-{jaar}@nl-feestdagen",
                f"DTSTAMP:{jaar}0101T000000Z",
                f"DTSTART;VALUE=DATE:{d:%Y%m%d}",
                f"DTEND;VALUE=DATE:{d + timedelta(days=1):%Y%m%d}",
                f"SUMMARY:{naam}",
                "TRANSP:TRANSPARENT",
                "END:VEVENT",
            ]
    regels.append("END:VCALENDAR")
    return "\r\n".join(regels) + "\r\n"


def als_json(jaren: range | tuple[int, ...]) -> str:
    uit = {
        str(j): {
            "werkdagen": werkdagen(j),
            "feestdagen": [{"naam": n, "datum": d.isoformat()} for n, d in feestdagen(j)],
        }
        for j in jaren
    }
    return json.dumps(uit, ensure_ascii=False, indent=1) + "\n"
