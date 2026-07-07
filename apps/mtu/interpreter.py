"""La machine de Turing UNIVERSELLE comme application (TP MTU). À COMPLÉTER.

L'interpréteur ne doit PAS réécrire de boucle d'exécution : il encode M puis
DÉLÈGUE à formlang.utm.UniversalTM.  -> Jour 4 (E4.2 / E4.4)."""
from __future__ import annotations
from formlang.utm import UniversalTM, encode
from .machines import ADD, SUB


class UniversalInterpreter:
    def __init__(self):
        self._U = UniversalTM()

    def run(self, machine, word, **kw):
        # TODO : encoder `machine` puis déléguer à self._U.run(<M>, word, **kw).
        encoded_m = encode(machine)
        return self._U.run(encoded_m, word, **kw)


def addition_via_utm(n: int, m: int) -> int:
    # TODO : lancer ADD via la machine universelle ; compter les '1' du ruban.
    word = "1" * n + "+" + "1" * m
    interp = UniversalInterpreter()
    res = interp.run(ADD, word)
    return res.tape.count("1")


def soustraction_via_utm(n: int, m: int) -> int:
    # TODO : si m > n -> 0 ; sinon lancer SUB via U.
    if m > n:
        return 0
    
    word = "1" * n + "-" + "1" * m
    
    interp = UniversalInterpreter()
    res = interp.run(SUB, word)
    
    return res.tape.count("1")
