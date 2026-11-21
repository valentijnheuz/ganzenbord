"""Het spel zelf: beurten, input() en print().

Start met:  python -m ganzenbord   (of: ganzenbord)
"""

from ganzenbord import spel


def speel_een_potje() -> None:
    """Speel één spel tussen twee spelers tot iemand wint of opgeeft."""
    # TODO:
    # - houd de posities van speler 1 en speler 2 bij
    # - vraag de speler die aan de beurt is om een commando (spel.lees_commando)
    # - bij ongeldige invoer: meld dat en vraag opnieuw
    # - bij "opgeven": de andere speler wint
    # - bij "rol": spel.rol_dobbelsteen() en spel.verplaats(...)
    # - check spel.heeft_gewonnen(...) en wissel van beurt
    print("Nog niet gemaakt!")


def main() -> None:
    while True:
        speel_een_potje()
        # TODO: vraag of de gebruiker nog een keer wil spelen
        break


if __name__ == "__main__":
    main()
