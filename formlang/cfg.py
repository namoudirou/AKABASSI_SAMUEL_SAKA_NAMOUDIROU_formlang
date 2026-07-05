"""Grammaire hors-contexte : génération bornée. À COMPLÉTER.  -> Jour 2 (E2.2)."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class CFG:
    rules: dict
    start: str
    nonterminals: set

    def generate(self, max_len: int) -> set:
        # TODO (E2.2) : énumérer les mots TERMINAUX dérivables de longueur <= max_len.
        max_symbols = 2 * max_len + 2

        results = set()
        seen = set()
        stack = [(self.start,)]

        while stack:
            form = stack.pop()
            if form in seen:
                continue
            seen.add(form)

            if len(form) > max_symbols:
                continue  # forme trop grosse, on abandonne cette branche

            nb_terminaux = sum(1 for s in form if s not in self.nonterminals)
            if nb_terminaux > max_len:
                continue  # déja trop long, inutile d'aller plus loin

            # plus de non-terminal dans la forme -> c'est un mot fini
            if all(s not in self.nonterminals for s in form):
                mot = "".join(form)
                if len(mot) <= max_len:
                    results.add(mot)
                continue

            # sinon on developpe le premier non-terminal rencontré
            idx = next(i for i, s in enumerate(form) if s in self.nonterminals)
            nt = form[idx]
            for prod in self.rules.get(nt, []):
                new_form = form[:idx] + prod + form[idx + 1:]
                if new_form not in seen:
                    stack.append(new_form)

        return results


def balanced_cfg() -> "CFG":
    # FOURNI : S -> S S | [ S ] | ( S ) | a | o | r | eps
    return CFG(
        rules={"S": [("S", "S"), ("[", "S", "]"), ("(", "S", ")"),
                     ("a",), ("o",), ("r",), ()]},
        start="S", nonterminals={"S"},
    )
