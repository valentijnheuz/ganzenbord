"""Het spel zelf: beurten, input() en print().

Start met:  python -m ganzenbord   (of: ganzenbord)
"""

from ganzenbord import spel

JA_NEE = {
  "j": "ja",
  "ja": "ja",
  "n": "nee",
  "nee": "nee"
}

def andere_speler(vorige_speler: int, spelers: dict[int, dict]) -> int:
    """Geef het nummer van de volgende speler terug."""
    ids = list(spelers.keys())
    
    if not ids:
        return None

    if vorige_speler is None:
        return ids[0]

    voorbij_vorige = [speler_id for speler_id in ids if speler_id > vorige_speler]

    if voorbij_vorige:
        return voorbij_vorige[0]

    return ids[0]

def speel_een_potje(spelers: dict[int, dict]) -> int:
    """Speel één spel tussen twee spelers tot iemand wint of opgeeft."""
    # - houd de posities van speler 1 en speler 2 bij
    speler = 1

    while True:
        # - vraag de speler die aan de beurt is om een commando (spel.lees_commando)
        command_str = input(f"{spelers[speler]['naam']} (vak {spelers[speler]['positie']}), rol (r) of opgeven (o)?")
        commando = spel.lees_commando(command_str)

        # - bij ongeldige invoer: meld dat en vraag opnieuw
        if commando is None:
            print("Dat snap ik niet! Druk (r) om te rollen of (o) om op te geven")
        elif commando == "opgeven": 
            print(f"{spelers[speler]['naam']} heeft opgegeven")
            spelers.pop(speler)
            if (len(spelers) == 1):
                winnaar = list(spelers.keys())[0]
                print(winnaar)
                print(f"{spelers[winnaar]['naam']} heeft gewonnen")
                return winnaar
            else:
                speler = speler if speler in spelers else andere_speler(speler, spelers)
        else:
            worp: int = spel.rol_dobbelsteen()
            nieuwe_positie = spel.verplaats(spelers[speler]['positie'], worp)
            print(f"{spelers[speler]['naam']} rolt een {worp} en gaat van vak {spelers[speler]['positie']} naar vak {nieuwe_positie}")
            spelers[speler]['positie'] = nieuwe_positie
            print(toon_bord({i: data['positie'] for i, data in spelers.items()}))
            if spel.heeft_gewonnen(nieuwe_positie):
                print(f"{spelers[speler]['naam']} heeft gewonnen!")
                return speler
            else:
                speler = andere_speler(speler, spelers)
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
            # als een speler op het huidige veld staat, geef dan zijn nummer
            spelers = "".join(str(s) for s, p in sorted(posities.items()) if p == veld)
            # vul teken met het spelernummer of een * als het veld het geluksgetal is en anders een .
            teken = spelers or ("*" if veld == spel.GELUKSGETAL else ".")
            # zet het teken in de velden lijst 
            velden.append(f"{teken:>2}")            
        regels.append(f"{start:>2}: " + " ".join(velden))

    return "\n".join(regels)

def lees_commando(invoer: str, een_dictionary: dict[str, str]) -> str | None:
    """Vertaal wat de speler typt naar een commando.

    "ja" of "j"      -> "ja"
    "nee" of "n"  -> "nee"
    al het andere     -> None (ongeldige invoer)
    Hoofdletters en spaties eromheen maken niet uit.
    """
    return een_dictionary.get(invoer.strip().lower())
    # if temp == "ja":
    #     return "ja"
    # elif temp == "j":
    #     return "ja"
    # elif temp == "nee" :
    #     return "nee"
    # elif temp == "n":
    #     return "nee"
    # else:
    #     return None

def main() -> None:
    aantal_spelers: int = 0
    spelers: dict[int, dict] = {}
    while True:
        antwoord: str = input("Hoeveel spelers doen er mee?")
        if antwoord.isdigit() and int(antwoord) > 1:
            aantal_spelers = int(antwoord)
            break
        elif antwoord.isdigit() and int(antwoord) < 2:
            print("Er moeten minstens 2 spelers meedoen")
        else:
            print("Dat snap ik niet, geef een getal")

    for i in range(1, aantal_spelers + 1):
        naam = input(f"Naam van speler {i}: ")
        spelers[i] = {"nummer": i, "naam": naam, "positie": 0}

    speel_een_potje(spelers)

    while True:
        antwoord = lees_commando(input("Wil je nog een keer spelen? (ja/nee) "), JA_NEE)
        if antwoord == "ja" and len(spelers) > 1: 
            for speler in spelers.values():
                speler['positie'] = 0
            speel_een_potje(spelers)
        elif antwoord == "ja" and len(spelers) == 1:
            print("Er moeten minstens 2 spelers meedoen om te kunnen spelen")
            break
        elif antwoord == "nee":
            print("Bedankt voor het spelen!")
            break
        else:
            print("Dat snap ik niet! Druk (ja) om nog een keer te spelen of (nee) om te stoppen")


if __name__ == "__main__":
    main()
