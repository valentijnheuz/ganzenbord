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
        if commando is None:
            print("Dat snap ik niet! Druk (r) om te rollen of (o) om op te geven")
        elif commando == "opgeven": 
            winnaar = andere_speler(speler)
            print(f"Speler {winnaar} heeft gewonnen")
            return winnaar
        else:
            worp: int = spel.rol_dobbelsteen()
            nieuwe_positie = spel.verplaats(posities[speler], worp)
            print(f"Speler {speler} rolt een {worp} en gaat van vak {posities[speler]} naar vak {nieuwe_positie}")
            posities[speler] = nieuwe_positie
            print(toon_bord(posities))
            if spel.heeft_gewonnen(nieuwe_positie):
                print(f"Speler {speler} heeft gewonnen!")
                return speler
            else:
                speler = andere_speler(speler)
        # - bij "opgeven": de andere speler wint
        # - bij "rol": spel.rol_dobbelsteen() en spel.verplaats(...)
        # - check spel.heeft_gewonnen(...) en wissel van beurt

def toon_bord(posities):
    regels = []
    # loop over 0 tot 64 met stappen van 16 (0, 16, 32, 48)
    for start in range(0, spel.EINDVAK + 1, 16):
        velden = []
        # loop over (0 -> 15), (16 -> 31), (32 -> 47) en (48 -> 63)
        for veld in range(start, min(start + 16, spel.EINDVAK + 1)):
            # als een speler op het huidige veld staat, geef dan z'n nummer
            spelers = "".join(str(s) for s, p in sorted(posities.items()) if p == veld)
            # vul teken met het spelernummer of een * als het veld het geluksgetal is en anders een .
            teken = spelers or ("*" if veld == spel.GELUKSGETAL else ".")
            # zet het teken in de velden lijst 
            velden.append(f"{teken:>2}")            
        regels.append(f"{start:>2}: " + " ".join(velden))

    return "\n".join(regels)

def lees_commando(invoer: str) -> str | None:
    """Vertaal wat de speler typt naar een commando.

    "ja" of "j"      -> "ja"
    "nee" of "n"  -> "nee"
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
            print("Dat snap ik niet! Druk (ja) om nog een keer te spelen of (nee) om te stoppen")


if __name__ == "__main__":
    main()
