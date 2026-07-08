"""Tests des exercices bonus."""
from formlang.regex import thompson
from apps.shield.detector import contains_or
from formlang.cfg import cyk_accepts, balanced_cfg_cnf
from apps.hashcons.hash_consing import hash_consing_10000_mots
from apps.mtu.machines import MUL

def test_thompson_equivalent_a_contains_or():
    # bonus jour 1 : la regex construite par Thompson doit accepter
    # exactement les memes mots que le detecteur AFD
    nfa = thompson("(a|o|r)*or(a|o|r)*")
    mots = ["aor", "ora", "aoa", "", "oar", "or", "aaor"]
    for w in mots:
        assert nfa.accepts(w) == contains_or(w), f"probleme sur {w!r}"


def test_cyk_reconnait_mots_equilibres():
    # bonus jour 2 : CYK sur la version CNF de la grammaire
    g = balanced_cfg_cnf()
    assert cyk_accepts(g, "[a]") is True
    assert cyk_accepts(g, "([])") is True
    assert cyk_accepts(g, "[a") is False
    assert cyk_accepts(g, "a]") is False


def test_bonus_hash_consing_10000_mots():
    # bonus jour 5 : mesure du hash-consing sur un grand nombre de mots
    h = hash_consing_10000_mots()
    assert h.total_nodes() >= 10000, "Le store doit avoir traité au moins 10 000 nœuds."
    assert h.compression() > 0.0, "Le taux de compression doit être supérieur à 0 grâce au partage."


def test_turing_multiplication_monolithique():
    # bonus Jour 4 : La machine de Turing MUL doit multiplier en une seule exécution
    assert MUL.run("111*11").tape.count("1") == 6
    assert MUL.run("11*111").tape.count("1") == 6
    assert MUL.run("1111*1").tape.count("1") == 4