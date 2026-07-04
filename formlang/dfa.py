"""AFD. À COMPLÉTER : run, accepts, minimize (Moore).  -> Jour 1 (E1.1, E1.2)."""
from __future__ import annotations
from dataclasses import dataclass, field
from collections import deque


@dataclass
class DFA:
    transitions: dict            # (state, sym) -> state
    start: str
    accept: set
    alphabet: set = field(default_factory=set)

    def __post_init__(self):
        if not self.alphabet:
            self.alphabet = {a for (_, a) in self.transitions}

    def run(self, w: str):
        # TODO (E1.1) : partir de self.start, suivre self.transitions lettre par
        # lettre ; renvoyer None si une transition manque, sinon l'état atteint.
        #raise NotImplementedError("DFA.run — à compléter (E1.1)")
        curr = self.start
        for c in w:
            curr = self.transitions.get((curr, c))
            if curr is None:
                return None
        return curr

    def accepts(self, w: str) -> bool:
        # TODO (E1.1) : True ssi run(w) in self.accept.
        #raise NotImplementedError("DFA.accepts — à compléter (E1.1)")
        res = self.run(w)
        return res is not None and res in self.accept

    # ----- fourni : utilitaires pour la minimisation --------------------------
    def _reachable(self) -> set:
        seen, todo = {self.start}, deque([self.start])
        while todo:
            s = todo.popleft()
            for a in self.alphabet:
                t = self.transitions.get((s, a))
                if t is not None and t not in seen:
                    seen.add(t)
                    todo.append(t)
        return seen

    def _completed(self):
        SINK = "__sink__"
        trans = dict(self.transitions)
        states = self._reachable()
        need = False
        for s in states:
            for a in self.alphabet:
                if (s, a) not in trans:
                    trans[(s, a)] = SINK
                    need = True
        if need:
            states = states | {SINK}
            for a in self.alphabet:
                trans[(SINK, a)] = SINK
        return states, trans

    def minimize(self) -> "DFA":
        # TODO (E1.2) : raffinement de partition (Moore).
        #raise NotImplementedError("DFA.minimize — à compléter (E1.2)")
        states, trans = self._completed()
        
        # Partition initiale : séparer les finaux des non-finaux
        # On utilise des frozenset pour pouvoir les mettre dans des ensembles
        finals = frozenset(s for s in states if s in self.accept)
        non_finals = frozenset(s for s in states if s not in self.accept)
        
        partition = {finals, non_finals} - {frozenset()}
        
        while True:
            # Associer chaque état au frozenset de son bloc actuel
            state_to_block = {}
            for block in partition:
                for s in block:
                    state_to_block[s] = block
            
            new_partition = set()
            for block in partition:
                # Regrouper les états du bloc selon leur signature de transition
                # Signature = pour chaque lettre de l'alphabet, quel est le bloc d'arrivée ?
                groups = {}
                for s in block:
                    sig = tuple(state_to_block[trans[(s, a)]] for a in sorted(self.alphabet))
                    groups.setdefault(sig, set()).add(s)
                
                for g in groups.values():
                    new_partition.add(frozenset(g))
            
            if new_partition == partition:
                break
            partition = new_partition

        # Reconstruction de l'AFD minimal
        # Représentant de chaque bloc (on prend une chaîne unique basée sur les membres du bloc)
        def block_name(b):
            return "|".join(sorted(list(b)))
        
        state_to_name = {s: block_name(b) for b in partition for s in b}
        
        new_start = state_to_name[self.start]
        new_accept = {state_to_name[s] for s in states if s in self.accept}
        new_transitions = {}
        
        for b in partition:
            rep = next(iter(b))
            rep_name = state_to_name[rep]
            for a in self.alphabet:
                dest = trans[(rep, a)]
                if dest in state_to_name: # Ignorer si le puits n'est pas utile ou conservé
                    new_transitions[(rep_name, a)] = state_to_name[dest]
                    
        return DFA(transitions=new_transitions, start=new_start, accept=new_accept, alphabet=self.alphabet)

    def num_states(self) -> int:
        st = {self.start}
        for (s, _), t in self.transitions.items():
            st.add(s)
            st.add(t)
        return len(st)
