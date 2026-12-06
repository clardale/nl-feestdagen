# nl-feestdagen

Welke dagen zijn feestdag in Nederland, en hoeveel werkdagen heeft het jaar? Pasen, Koningsdag,
Hemelvaart, Pinksteren en Kerst in Python, berekend in plaats van overgetypt, zonder afhankelijkheden.

```python
from datetime import date
from nl_feestdagen import feestdagen, is_feestdag, werkdagen

feestdagen(2027)               # [("Nieuwjaarsdag", date(2027, 1, 1)), ("1e Paasdag", date(2027, 3, 28)), ...]
is_feestdag(date(2026, 12, 25))  # True
werkdagen(2026)                # 255
```

Installeren: `pip install git+https://github.com/clardale/nl-feestdagen`

- Algemeen erkende feestdagen: Nieuwjaarsdag, 1e en 2e Paasdag, Koningsdag (27 april, 26 april als
  dat een zondag is), Hemelvaartsdag, 1e en 2e Pinksterdag, 1e en 2e Kerstdag.
- Werkdag = maandag t/m vrijdag zonder feestdag. Goede Vrijdag, Bevrijdingsdag en
  Sinterklaas/Kerstavond tellen als werkdag.
- Zonder Python: [`data/feestdagen.ics`](data/feestdagen.ics) (agenda, 2026-2035) en
  [`data/feestdagen.json`](data/feestdagen.json) (feestdagen en aantal werkdagen per jaar).
  Raw-adres: `https://raw.githubusercontent.com/clardale/nl-feestdagen/main/data/feestdagen.ics`.

Liever een pagina? Per jaar met een overzicht per maand en wat het voor je uurtarief betekent:
[zzp.clardale.com/werkdagen/2026](https://zzp.clardale.com/werkdagen/2026). Zie ook
[nl-schoolvakanties](https://github.com/clardale/nl-schoolvakanties) en
[nl-handelsrente](https://github.com/clardale/nl-handelsrente).

Als dataset (csv, met de schoolvakanties erbij): [Hugging Face](https://huggingface.co/datasets/clardale/nl-feestdagen-schoolvakanties) en [Kaggle](https://www.kaggle.com/datasets/clardale/nl-feestdagen-schoolvakanties) (CC0).

Licentie: MIT.
