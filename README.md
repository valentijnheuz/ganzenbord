# Ganzenbord

Ganzenbord voor twee spelers in de terminal.

## Nodig

Python 3.10 of nieuwer. Installeer via https://www.python.org/downloads/
en vink tijdens de installatie **"Add python.exe to PATH"** aan.
Controleer in PowerShell met: `py --version`

## Eenmalig installeren

Open PowerShell in de map `ganzenbord` en typ:

```powershell
py -m venv .venv                 # maak een eigen Python-omgeving
.venv\Scripts\Activate.ps1       # zet hem aan
pip install -e ".[dev]"          # installeer het project + pytest
```

Krijg je bij de tweede regel een rode fout over "running scripts is disabled"?
Typ dan één keer dit en probeer het opnieuw:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Gebruik je de gewone Opdrachtprompt (cmd) in plaats van PowerShell?
Dan zet je de omgeving aan met `.venv\Scripts\activate.bat`.

Elke keer dat je een nieuwe terminal opent, zet je de omgeving weer aan.
Je ziet dan `(.venv)` vooraan de regel staan.

## Spelen

```powershell
python -m ganzenbord
```

## Testen

```powershell
pytest          # alle tests
pytest -v       # met de naam van elke test
pytest -k rol   # alleen tests met "rol" in de naam
```

## Waar staat wat

| Bestand | Wat |
|---|---|
| `ganzenbord\spel.py` | De spelregels (zonder `input`/`print`), makkelijk te testen |
| `ganzenbord\main.py` | Het spel: beurten, vragen stellen, uitslag tonen |
| `tests\test_spel.py` | Tests voor de spelregels |
| `pyproject.toml` | Projectinstellingen en dependencies |

Een nieuwe library nodig? Zet hem in `pyproject.toml` onder `dependencies`
en draai opnieuw `pip install -e ".[dev]"`.

## Werkwijze

In het begin falen bijna alle tests: de functies in `spel.py` zijn nog leeg.
Haal één `raise NotImplementedError` weg, schrijf de code, draai `pytest`,
en ga door tot alles groen is. Maak daarna het spel af in `main.py`.

## Editor

In VS Code: installeer de extensie "Python", open de map `ganzenbord` en kies
bij "Select Interpreter" de `.venv`. Via het reageerbuisje links kun je de
tests dan ook met één klik draaien.
