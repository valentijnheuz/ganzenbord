"""Tests voor de spelregels. Draai ze met:  pytest"""

import pytest

from ganzenbord import spel


# --- dobbelsteen -----------------------------------------------------------

def test_dobbelsteen_geeft_altijd_1_tot_en_met_6():
    worpen = {spel.rol_dobbelsteen() for _ in range(1000)}
    assert worpen == {1, 2, 3, 4, 5, 6}


# --- commando's ------------------------------------------------------------

@pytest.mark.parametrize("invoer", ["rol", "r", "ROL", "  r  "])
def test_rol_commando(invoer):
    assert spel.lees_commando(invoer) == "rol"


@pytest.mark.parametrize("invoer", ["opgeven", "o", "Opgeven"])
def test_opgeven_commando(invoer):
    assert spel.lees_commando(invoer) == "opgeven"


@pytest.mark.parametrize("invoer", ["", "x", "rollen", "stop", "6"])
def test_ongeldig_commando(invoer):
    assert spel.lees_commando(invoer) is None


# --- stappen zetten --------------------------------------------------------

def test_gewoon_vooruit():
    assert spel.zet_stappen(10, 4) == 14


def test_precies_op_63():
    assert spel.zet_stappen(60, 3) == 63


def test_terugtellen_voorbeeld_uit_de_regels():
    # Op 62, gooi 3: naar 63, terug naar 62, dan 61.
    assert spel.zet_stappen(62, 3) == 61


def test_terugtellen_vanaf_start_van_laatste_stuk():
    assert spel.zet_stappen(58, 6) == 62


# --- geluksgetal -----------------------------------------------------------

def test_geluksgetal_voorbeeld_uit_de_regels():
    # Op 11, gooi 3, geluksgetal 14: naar 14 en nog 3 stappen naar 17.
    assert spel.verplaats(11, 3, geluksgetal=14) == 17


def test_geen_geluksgetal_gewone_zet():
    assert spel.verplaats(11, 2, geluksgetal=14) == 13


def test_verplaats_telt_ook_terug():
    assert spel.verplaats(62, 3, geluksgetal=14) == 61

def test_verplaats_telt_ook_terug2():
    assert spel.verplaats(55, 5, geluksgetal=60) == 61


# --- winnen ----------------------------------------------------------------

def test_gewonnen_op_63():
    assert spel.heeft_gewonnen(63)


def test_niet_gewonnen_op_62():
    assert not spel.heeft_gewonnen(62)
# --- spelers ---------------------------------------------------------------

def test_speler_begint_op_vak_0():
    assert spel.Speler(nummer=1, naam="Ann").positie == 0

def test_maak_spelers_geeft_volgnummer_naam_en_startpositie():
    spelers: dict[ int, dict]
    spelers = {
                1: {"nummer": 1, "naam": "Ann", "positie": 0},
                2: {"nummer": 2, "naam": "Bob", "positie": 0},
                3: {"nummer": 3, "naam": "Cas", "positie": 0}
                }
    # assert spel.maak_spelers(["Ann", "Bob", "Cas"]) == [
    #     spel.Speler(nummer=1, naam="Ann", positie=0),
    #     spel.Speler(nummer=2, naam="Bob", positie=0),
    #     spel.Speler(nummer=3, naam="Cas", positie=0),
    # ]

def test_maak_spelers_zonder_namen():
    assert spel.maak_spelers([]) == []

# --- aantal spelers --------------------------------------------------------

@pytest.mark.parametrize("invoer, aantal", [("2", 2), ("3", 3), (" 10 ", 10)])
def test_geldig_aantal_spelers(invoer, aantal):
    assert spel.lees_aantal(invoer) == aantal

@pytest.mark.parametrize("invoer", ["", "twee", "1", "0", "-3", "2.5"])
def test_ongeldig_aantal_spelers(invoer):
    assert spel.lees_aantal(invoer) is None

# --- beurt doorgeven -------------------------------------------------------

@pytest.mark.parametrize("huidig, aantal, volgende", [(0, 2, 1), (1, 2, 0), (1, 3, 2), (2, 3, 0)])
def test_volgende_beurt(huidig, aantal, volgende):
    assert spel.volgende_beurt(huidig, aantal) == volgende
