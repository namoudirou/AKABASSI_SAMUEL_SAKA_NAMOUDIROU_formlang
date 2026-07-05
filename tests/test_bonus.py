"""Tests des exercices bonus."""
from formlang.regex import thompson
from apps.shield.detector import contains_or


def test_thompson_equivalent_a_contains_or():
    # bonus jour 1 : la regex construite par Thompson doit accepter
    # exactement les memes mots que le detecteur AFD
    nfa = thompson("(a|o|r)*or(a|o|r)*")
    mots = ["aor", "ora", "aoa", "", "oar", "or", "aaor"]
    for w in mots:
        assert nfa.accepts(w) == contains_or(w), f"probleme sur {w!r}"
