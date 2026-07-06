"""Automate d'arbres ascendant (BUTA) générique. À COMPLÉTER : run, accepts,
product.  -> Jour 3 (E3.1, E3.4)."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Hashable


@dataclass(frozen=True)
class Term:
    symbol: str
    children: tuple["Term", ...] = ()
    label: Optional[str] = None


class _Reject:
    __slots__ = ()
    def __repr__(self):
        return "REJECT"


REJECT = _Reject()


class TreeAutomaton:
    def __init__(self, final_states):
        self.delta: dict[tuple[str, tuple], Hashable] = {}
        self.final: set = set(final_states)

    def add_rule(self, symbol: str, child_states, result) -> None:
        # FOURNI
        self.delta[(symbol, tuple(child_states))] = result

    def run(self, t: "Term"):
        # TODO (E3.1) : étiquetage POST-ORDRE (feuilles -> racine).
        # on calcule d'abord les etats des enfants (post-ordre = feuilles avant le noeud)
        child_states = tuple(self.run(c) for c in t.children)

        # si un enfant est deja rejeté, pas la peine de chercher une règle
        if any(cs is REJECT for cs in child_states):
            return REJECT

        key = (t.symbol, child_states)
        if key not in self.delta:
            return REJECT  # pas de règle pour cette combinaison -> rejet
        return self.delta[key]

    def accepts(self, t: "Term") -> bool:
        # TODO (E3.1) : True ssi run(t) in self.final.
        return self.run(t) in self.final


def product(a1: "TreeAutomaton", a2: "TreeAutomaton") -> "TreeAutomaton":
    # TODO (E3.4) : automate produit, L = L(a1) inter L(a2).
    finals = {(f1, f2) for f1 in a1.final for f2 in a2.final}
    P = TreeAutomaton(final_states=finals)

    for (sym1, states1), res1 in a1.delta.items():
        for (sym2, states2), res2 in a2.delta.items():
            if sym1 == sym2 and len(states1) == len(states2):
                paired_states = tuple(zip(states1, states2))
                P.add_rule(sym1, paired_states, (res1, res2))

    return P
