"""De spelregels van Ganzenbord.

Zet hier de logica neer die je los kunt testen, zonder input() of print().
Elke functie hieronder heeft tests in tests/test_spel.py.
Haal 'raise NotImplementedError' weg en schrijf je eigen code.
"""

import random

EINDVAK = 63
GELUKSGETAL = 14  # Kies je eigen geluksgetal!


def rol_dobbelsteen() -> int:
    """Geef een willekeurig getal van 1 tot en met 6 terug."""
    return random.randint(1, 6)


def lees_commando(invoer: str) -> str | None:
    """Vertaal wat de speler typt naar een commando.

    "rol" of "r"      -> "rol"
    "opgeven" of "o"  -> "opgeven"
    al het andere     -> None (ongeldige invoer)
    Hoofdletters en spaties eromheen maken niet uit.
    """
    temp: str = invoer.strip().lower()
    if temp == "rol":
        return "rol"
    elif temp == "r":
        return "rol"
    elif temp == "opgeven" :
        return "opgeven"
    elif temp == "o":
        return "opgeven"
    else:
        return None

# dit geeft aan dat als je over het eindvak heen gaat en nog een deel van je worp over hebt, dat je positie dan word terug geteld
def zet_stappen(positie: int, stappen: int) -> int:
    """Loop een aantal stappen vooruit.

    Kom je voorbij het eindvak, dan tel je de rest terug.
    Voorbeeld: op 62 met 3 stappen -> 63, 62, 61 -> eindigt op 61.
    """
    nieuwe_positie = positie + stappen
    if nieuwe_positie > EINDVAK:
        return EINDVAK - (nieuwe_positie - EINDVAK)
    else:
        return nieuwe_positie

def verplaats(positie: int, worp: int, geluksgetal: int = GELUKSGETAL) -> int:
    """Bereken de nieuwe positie na een worp.

    Kom je op het geluksgetal terecht, dan zet je nog een keer
    hetzelfde aantal stappen.
    Voorbeeld: op 11, worp 3, geluksgetal 14 -> 14 -> 17.
    """
    nieuwe_positie = zet_stappen(positie, worp)
    if nieuwe_positie == geluksgetal: 
        print( f"geluksgetal bereikt! Speler mocht nog een keer {worp} stappen zetten")
        return zet_stappen(nieuwe_positie, worp)
    else:
        return nieuwe_positie


def heeft_gewonnen(positie: int) -> bool:
    """True als de speler precies op het eindvak staat."""
    return positie == EINDVAK