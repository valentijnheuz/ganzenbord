"""Het spel zelf: beurten, input() en print().

Start met:  python -m ganzenbord   (of: ganzenbord)
"""

from ganzenbord import spel

def andere_speler(speler: int) -> int:
    if speler == 1:
        return 2
    else:
        return 1

def speel_een_potje() -> int:
    """Speel één spel tussen twee spelers tot iemand wint of opgeeft."""
    # - houd de posities van speler 1 en speler 2 bij
    posities = {1: 0, 2: 0}
    speler = 1

    while True:
        # - vraag de speler die aan de beurt is om een commando (spel.lees_commando)
        commando = spel.lees_commando(input(f"Speler {speler} (vak {posities[speler]}), rol (r) of opgeven (o)?"))

        # - bij ongeldige invoer: meld dat en vraag opnieuw
        if commando == None:
            print("Dat snap ik niet! Druk (r) om te rollen of (o) om op te geven")
        elif commando == "opgeven": 
            winnaar = andere_speler(speler)
            print(f"Speler {winnaar} heeft gewonnen")
            return winnaar
        else:
            worp: int = spel.rol_dobbelsteen()
            nieuwe_positie = spel.verplaats(posities[speler], worp)
            if spel.heeft_gewonnen(nieuwe_positie):
                print(f"speler {speler} heeft gewonnen!")
                return speler
            else:
                posities[speler] = nieuwe_positie
                speler = andere_speler(speler)
        # - bij "opgeven": de andere speler wint
        # - bij "rol": spel.rol_dobbelsteen() en spel.verplaats(...)
        # - check spel.heeft_gewonnen(...) en wissel van beurt
    print("Speel een potje - Nog niet gemaakt!")


def lees_commando(invoer: str) -> str | None:
    """Vertaal wat de speler typt naar een commando.

    "rol" of "r"      -> "rol"
    "opgeven" of "o"  -> "opgeven"
    al het andere     -> None (ongeldige invoer)
    Hoofdletters en spaties eromheen maken niet uit.
    """
    temp: str = invoer.strip().lower()
    if temp == "ja":
        return "ja"
    elif temp == "j":
        return "ja"
    elif temp == "nee" :
        return "nee"
    elif temp == "n":
        return "nee"
    else:
        return None

def main() -> None:
    speel_een_potje()

    while True:
        antwoord = lees_commando(input("Wil je nog een keer spelen? (ja/nee) "))
        if antwoord == "ja": 
            speel_een_potje()
        elif antwoord == "nee":
            print("Bedankt voor het spelen!")
            break
        else:
            print("Dat snap ik niet! Druk (ja) om nog een keer te spelen of (nee) om op te geven")


if __name__ == "__main__":
    main()
