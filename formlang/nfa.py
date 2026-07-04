"""AFN (eps = ''). À COMPLÉTER : to_dfa par sous-ensembles.  -> Jour 1 (E1.3)."""
from __future__ import annotations
from dataclasses import dataclass, field
from .dfa import DFA


@dataclass
class NFA:
    transitions: dict            # (state, sym|'') -> set(states)
    start: str
    accept: set
    alphabet: set = field(default_factory=set)

    def __post_init__(self):
        if not self.alphabet:
            self.alphabet = {a for (_, a) in self.transitions if a != ""}

    # ----- fourni -------------------------------------------------------------
    def _eps_closure(self, states: frozenset) -> frozenset:
        stack, clos = list(states), set(states)
        while stack:
            s = stack.pop()
            for t in self.transitions.get((s, ""), ()):
                if t not in clos:
                    clos.add(t)
                    stack.append(t)
        return frozenset(clos)

    def _move(self, states: frozenset, a: str) -> frozenset:
        out = set()
        for s in states:
            out |= self.transitions.get((s, a), set())
        return frozenset(out)

    def accepts(self, w: str) -> bool:
        cur = self._eps_closure(frozenset({self.start}))
        for c in w:
            cur = self._eps_closure(self._move(cur, c))
        return any(s in self.accept for s in cur)

    # ----- à compléter --------------------------------------------------------
    def to_dfa(self) -> DFA:
        # TODO (E1.3) : construction des sous-ensembles.
        #raise NotImplementedError("NFA.to_dfa — à compléter (E1.3)")
        init_state = self._eps_closure(frozenset({self.start}))
        
        dfa_transitions = {}
        dfa_accept = set()
        
        # Pour le parcours, on utilise le frozenset comme identifiant d'état du DFA
        todo = [init_state]
        seen = {init_state}
        
        # Associer un nom unique (chaîne de caractères) à chaque frozenset
        def get_name(states_set):
            if not states_set:
                return "__dead__"
            return "|".join(sorted(list(states_set)))
            
        while todo:
            curr_states = todo.pop()
            curr_name = get_name(curr_states)
            
            if any(s in self.accept for s in curr_states):
                dfa_accept.add(curr_name)
                
            for a in sorted(self.alphabet):
                next_states = self._eps_closure(self._move(curr_states, a))
                if next_states: # On ne crée la transition que s'il y a des états cibles
                    next_name = get_name(next_states)
                    dfa_transitions[(curr_name, a)] = next_name
                    if next_states not in seen:
                        seen.add(next_states)
                        todo.append(next_states)
                        
        return DFA(transitions=dfa_transitions, start=get_name(init_state), accept=dfa_accept, alphabet=self.alphabet)

