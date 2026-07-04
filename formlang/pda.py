"""Automate à pile (acceptation pile vide). À COMPLÉTER.  -> Jour 2 (E2.1)."""
from __future__ import annotations


class DelimiterPDA:
    def __init__(self, pairs=(("[", "]"), ("(", ")")), ignore=("a", "o", "r", "e")):
        self.open = {o for o, _ in pairs}
        self.match = {c: o for o, c in pairs}     # fermant -> ouvrant attendu
        self.ignore = set(ignore)

    def accepts(self, w: str) -> bool:
        # TODO (E2.1) : avec une pile (list).
        #raise NotImplementedError("DelimiterPDA.accepts — à compléter (E2.1)")
        stack = []
        for c in w:
            if c in self.open:
                stack.append(c)
            elif c in self.match:
                # Si la pile est vide ou que le sommet ne correspond pas à l'ouvrant attendu
                if not stack or stack[-1] != self.match[c]:
                    return False
                stack.pop()
            elif c in self.ignore:
                continue
            else:
                # Tout caractère inconnu non ignoré invalide la chaîne
                return False
                
        # Acceptation si et seulement si la pile est complètement vide à la fin
        return len(stack) == 0
