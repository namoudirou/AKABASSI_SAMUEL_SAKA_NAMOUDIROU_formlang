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


def cyk_accepts(cfg: "CFG", word: str) -> bool:
    """Algo de CYK. Suppose cfg en forme normale de Chomsky :
    chaque regle est A -> (a,)  ou  A -> (B, C).  Bonus jour 2."""
    n = len(word)
    if n == 0:
        return () in cfg.rules.get(cfg.start, [])

    # table[i][j] = ensemble des non-terminaux qui derivent word[i..j] (inclus)
    table = [[set() for _ in range(n)] for _ in range(n)]

    # sous-mots de longueur 1
    for i, c in enumerate(word):
        for nt, prods in cfg.rules.items():
            if (c,) in prods:
                table[i][i].add(nt)

    # sous-mots de longueur croissante
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            for k in range(i, j):  # point de coupe
                gauche, droite = table[i][k], table[k + 1][j]
                for nt, prods in cfg.rules.items():
                    for prod in prods:
                        if len(prod) == 2 and prod[0] in gauche and prod[1] in droite:
                            table[i][j].add(nt)

    return cfg.start in table[0][n - 1]


def balanced_cfg_cnf() -> "CFG":
    # equivalent CNF de balanced_cfg, juste pour le bonus CYK
    # S -> a | o | r | SS | LB M | LP N | LB RB | LP RP
    # M -> S RB      N -> S RP
    # (LB RB et LP RP en plus : cas ou le contenu entre delimiteurs est vide,
    # sinon "[]" et "()" tout seuls sont indérivables en CNF stricte)
    return CFG(
        rules={
            "S": [("a",), ("o",), ("r",), ("S", "S"),
                  ("LB", "M"), ("LP", "N"),
                  ("LB", "RB"), ("LP", "RP")],  # <-- ajout
            "M": [("S", "RB")],
            "N": [("S", "RP")],
            "LB": [("[",)], "RB": [("]",)],
            "LP": [("(",)], "RP": [(")",)],
        },
        start="S", nonterminals={"S", "M", "N", "LB", "RB", "LP", "RP"},
    )
