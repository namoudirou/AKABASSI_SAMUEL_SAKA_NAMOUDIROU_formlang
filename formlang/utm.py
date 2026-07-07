"""Machine universelle. À COMPLÉTER : encode/decode et run.  -> Jour 4 (E4.2)."""
from __future__ import annotations
import json
from .turing import TuringMachine, TMResult


def encode(machine: "TuringMachine") -> str:
    # TODO (E4.2) : linéarisation INJECTIVE de M en JSON (chaîne <M>).
    serialized_transitions = {
        f"{q}➔{a}": [q_next, b, d]
        for (q, a), (q_next, b, d) in machine.transitions.items()
    }
    
    data = {
        "transitions": serialized_transitions,
        "start": machine.start,
        "accept": list(machine.accept),
        "blank": machine.blank,
        "reject": list(machine.reject)
    }
    return json.dumps(data)

def decode(desc: str) -> "TuringMachine":
    # TODO (E4.2) : reconstruire M depuis <M> (réciproque exacte de encode).
    data = json.loads(desc)
    
    transitions = {}
    for key, values in data["transitions"].items():
        q, a = key.split("➔")
        transitions[(q, a)] = (values[0], values[1], values[2])
        
    return TuringMachine(
        transitions=transitions,
        start=data["start"],
        accept=set(data["accept"]),
        blank=data["blank"],
        reject=set(data["reject"])
    )


class UniversalTM:
    def run(self, encoded_machine: str, word: str, **kw) -> "TMResult":
        # TODO (E4.2) : U décode <M> puis simule sur w.
        machine = decode(encoded_machine)
        return machine.run(word, **kw)
