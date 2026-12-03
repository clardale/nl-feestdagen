from datetime import date

from nl_feestdagen import als_ics, als_json, feestdagen, is_feestdag, pasen, werkdagen


def test_pasen_bekende_jaren():
    assert pasen(2026) == date(2026, 4, 5)
    assert pasen(2027) == date(2027, 3, 28)
    assert pasen(2029) == date(2029, 4, 1)
    assert pasen(2030) == date(2030, 4, 21)


def test_koningsdag_op_zondag_is_26_april():
    assert dict(feestdagen(2026))["Koningsdag"] == date(2026, 4, 27)
    assert dict(feestdagen(2027))["Koningsdag"] == date(2027, 4, 27)
    assert dict(feestdagen(2021))["Koningsdag"] == date(2021, 4, 27)
    assert dict(feestdagen(2025))["Koningsdag"] == date(2025, 4, 26)  # 27 april 2025 is zondag


def test_hemelvaart_en_pinksteren_2026():
    d = dict(feestdagen(2026))
    assert d["Hemelvaartsdag"] == date(2026, 5, 14)
    assert d["2e Pinksterdag"] == date(2026, 5, 25)


def test_is_feestdag():
    assert is_feestdag(date(2026, 12, 25))
    assert not is_feestdag(date(2026, 12, 24))


def test_werkdagen_2026():
    # 2026: 261 weekdagen min 6 feestdagen op een werkdag
    assert werkdagen(2026) == 255


def test_agenda_en_json():
    ics = als_ics(range(2026, 2031))
    assert ics.count("BEGIN:VEVENT") == 45
    assert '"werkdagen": 255' in als_json((2026,))
