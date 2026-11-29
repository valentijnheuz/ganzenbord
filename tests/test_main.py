"""Tests voor main.py. We vervangen input() en de dobbelsteen,
zodat het spel voorspelbaar verloopt. Draai ze met:  pytest"""

import pytest

from ganzenbord import main, spel


def stel_invoer_in(monkeypatch, antwoorden):
    """Laat input() de antwoorden één voor één teruggeven."""
    rij = iter(antwoorden)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(rij))


def stel_worpen_in(monkeypatch, worpen):
    """Laat de dobbelsteen de worpen één voor één teruggeven."""
    rij = iter(worpen)
    monkeypatch.setattr(spel, "rol_dobbelsteen", lambda: next(rij))


# --- andere_speler ---------------------------------------------------------

def test_na_speler_1_komt_speler_2():
    assert main.andere_speler(1) == 2


def test_na_speler_2_komt_speler_1():
    assert main.andere_speler(2) == 1


# --- lees_commando (ja/nee) ------------------------------------------------

@pytest.mark.parametrize("invoer", ["ja", "j", "JA", "  j  "])
def test_ja_commando(invoer):
    assert main.lees_commando(invoer, main.JA_NEE) == "ja"


@pytest.mark.parametrize("invoer", ["nee", "n", "Nee", " n "])
def test_nee_commando(invoer):
    assert main.lees_commando(invoer, main.JA_NEE) == "nee"


@pytest.mark.parametrize("invoer", ["", "x", "jawel", "r", "o"])
def test_ongeldig_ja_nee(invoer):
    assert main.lees_commando(invoer, main.JA_NEE) is None


# --- speel_een_potje -------------------------------------------------------

def test_speler_1_geeft_op_dan_wint_speler_2(monkeypatch, capsys):
    stel_invoer_in(monkeypatch, ["o"])
    assert main.speel_een_potje() == 2
    assert "Speler 2 heeft gewonnen" in capsys.readouterr().out


def test_speler_2_geeft_op_dan_wint_speler_1(monkeypatch):
    stel_invoer_in(monkeypatch, ["r", "o"])
    stel_worpen_in(monkeypatch, [3])
    assert main.speel_een_potje() == 1


def test_ongeldige_invoer_wordt_gemeld_en_opnieuw_gevraagd(monkeypatch, capsys):
    stel_invoer_in(monkeypatch, ["blabla", "o"])
    assert main.speel_een_potje() == 2
    assert "Dat snap ik niet!" in capsys.readouterr().out


def test_beurt_wisselt_en_positie_wordt_onthouden(monkeypatch, capsys):
    # Speler 1 gooit 4, speler 2 gooit 2, daarna geeft speler 1 op.
    stel_invoer_in(monkeypatch, ["r", "r", "o"])
    stel_worpen_in(monkeypatch, [4, 2])
    assert main.speel_een_potje() == 2
    uit = capsys.readouterr().out
    assert "Speler 1 rolt een 4 en gaat van vak 0 naar vak 4" in uit
    assert "Speler 2 rolt een 2 en gaat van vak 0 naar vak 2" in uit


def test_prompt_toont_huidige_vak(monkeypatch):
    vragen = []
    antwoorden = iter(["r", "r", "o"])

    def nep_input(prompt=""):
        vragen.append(prompt)
        return next(antwoorden)

    monkeypatch.setattr("builtins.input", nep_input)
    stel_worpen_in(monkeypatch, [5, 1])
    main.speel_een_potje()
    assert "Speler 1 (vak 0)" in vragen[0]
    assert "Speler 2 (vak 0)" in vragen[1]
    assert "Speler 1 (vak 5)" in vragen[2]


def test_precies_op_63_wint(monkeypatch, capsys):
    # Speler 1 komt in tien worpen van 6 op 60, speler 2 blijft 1 gooien.
    # Daarna gooit speler 1 een 3 en staat precies op 63.
    worpen = []
    for _ in range(10):
        worpen += [6, 1]
    worpen.append(3)
    stel_invoer_in(monkeypatch, ["r"] * len(worpen))
    stel_worpen_in(monkeypatch, worpen)
    assert main.speel_een_potje() == 1
    assert "Speler 1 heeft gewonnen!" in capsys.readouterr().out


def test_geluksgetal_zet_nog_eens_dezelfde_stappen(monkeypatch, capsys):
    # Geluksgetal is 14. Speler 1 gooit 6, 5 (vak 11), dan 3 -> 14 -> 17.
    stel_invoer_in(monkeypatch, ["r", "r", "r", "r", "r", "o"])
    stel_worpen_in(monkeypatch, [6, 1, 5, 1, 3])
    main.speel_een_potje()
    uit = capsys.readouterr().out
    assert "geluksgetal bereikt" in uit
    assert "Speler mocht nog een keer 3 stappen zetten" in uit


# --- main ------------------------------------------------------------------

def test_main_stopt_na_nee(monkeypatch, capsys):
    potjes = []
    monkeypatch.setattr(main, "speel_een_potje", lambda: potjes.append(1))
    stel_invoer_in(monkeypatch, ["nee"])
    main.main()
    assert len(potjes) == 1
    assert "Bedankt voor het spelen!" in capsys.readouterr().out


def test_main_speelt_opnieuw_na_ja(monkeypatch):
    potjes = []
    monkeypatch.setattr(main, "speel_een_potje", lambda: potjes.append(1))
    stel_invoer_in(monkeypatch, ["ja", "j", "n"])
    main.main()
    assert len(potjes) == 3


def test_main_meldt_ongeldig_antwoord(monkeypatch, capsys):
    monkeypatch.setattr(main, "speel_een_potje", lambda: None)
    stel_invoer_in(monkeypatch, ["misschien", "nee"])
    main.main()
    assert "Dat snap ik niet!" in capsys.readouterr().out
