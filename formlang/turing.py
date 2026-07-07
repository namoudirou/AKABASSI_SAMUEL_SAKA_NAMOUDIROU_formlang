"""Machine de Turing déterministe (ruban dict bi-infini). À COMPLÉTER : run.
-> Jour 4 (E4.1)."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class TMResult:
    accepted: bool
    tape: str
    steps: int
    trace: list = field(default_factory=list)


@dataclass
class TuringMachine:
    transitions: dict           # (q, a) -> (q', b, d in {'L','R','S'})
    start: str
    accept: set
    blank: str = "_"
    reject: set = field(default_factory=set)

    # ----- fourni -------------------------------------------------------------
    def _read(self, tape: dict) -> str:
        if not tape:
            return ""
        lo, hi = min(tape), max(tape)
        return "".join(tape.get(i, self.blank) for i in range(lo, hi + 1)).strip(self.blank)

    def _window(self, tape: dict) -> str:
        if not tape:
            return ""
        lo, hi = min(tape), max(tape)
        return "".join(tape.get(i, self.blank) for i in range(lo, hi + 1))

    # ----- à compléter --------------------------------------------------------
    def run(self, word: str, max_steps: int = 1_000_000, trace: bool = False) -> "TMResult":
        # TODO (E4.1)
        tape = {i: char for i, char in enumerate(word)}
        head = 0
        state = self.start
        steps = 0
        trace_list = []

        while steps < max_steps:
            current_char = tape.get(head, self.blank)
            
            if trace:
                trace_list.append((head, state, self._window(tape)))

            if state in self.accept:
                return TMResult(accepted=True, tape=self._read(tape), steps=steps, trace=trace_list)
            if state in self.reject:
                return TMResult(accepted=False, tape=self._read(tape), steps=steps, trace=trace_list)

            if (state, current_char) not in self.transitions:
                return TMResult(accepted=False, tape=self._read(tape), steps=steps, trace=trace_list)

            next_state, write_char, direction = self.transitions[(state, current_char)]
            tape[head] = write_char
            
            if direction == 'L':
                head -= 1
            elif direction == 'R':
                head += 1

            state = next_state
            steps += 1

        return TMResult(accepted=False, tape=self._read(tape), steps=steps, trace=trace_list)