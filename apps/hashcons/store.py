"""Hash-consing : partage de structure (DAG) sur formlang.tree.Term. À COMPLÉTER.
-> TP arbres (E4 intern/partage, E5 round-trip, Q5 compression).

Règle « gate » : INSTANCIER formlang.tree.Term, ne pas le réécrire."""
from __future__ import annotations
from formlang.tree import Term

NodeId = int


class CompactStore:
    def __init__(self):
        self._nodes: list[tuple] = []          # id -> (symbol, label, kids_ids)
        self._table: dict[tuple, NodeId] = {}   # clé canonique -> id
        self._total = 0

    def intern(self, t: Term) -> NodeId:
        # TODO (E4)
        # on interne d'abord les enfants (recursif) pour avoir leurs ids
        kids_ids = tuple(self.intern(c) for c in t.children)

        self._total += 1  # on compte chaque appel, meme si ca finit partage

        key = (t.symbol, t.label, kids_ids)
        if key in self._table:
            return self._table[key]  # deja vu, on partage

        nid = len(self._nodes)
        self._nodes.append(key)
        self._table[key] = nid
        return nid

    def get(self, nid: NodeId) -> Term:
        # TODO (E5) : reconstruire l'arbre interné (round-trip exact).
        symbol, label, kids_ids = self._nodes[nid]
        kids = tuple(self.get(k) for k in kids_ids)
        return Term(symbol, kids, label)

    def total_nodes(self) -> int:
        return self._total

    def unique_nodes(self) -> int:
        return len(self._nodes)

    def compression(self) -> float:
        # TODO (Q5) : 1 - uniques/total (0 si total == 0).
        if self._total == 0:
            return 0.0
        return 1 - self.unique_nodes() / self._total
