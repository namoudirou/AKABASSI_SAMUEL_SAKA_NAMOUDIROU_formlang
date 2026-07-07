"""Calculatrice unaire. À COMPLÉTER.  -> Jour 4 (E4.3)."""
from .machines import ADD, SUB
from .interpreter import addition_via_utm, soustraction_via_utm

def _ones(s: str) -> int:
    return s.count("1")


class Calculatrice:
    def addition(self, n: int, m: int) -> int:
        # TODO (E4.3)
        return addition_via_utm(n, m)

    def soustraction(self, n: int, m: int) -> int:   # tronquée à 0
        # TODO (E4.3)
        return soustraction_via_utm(n, m)

    def multiplication(self, n: int, m: int) -> int:
        # TODO (E4.3)
        res = 0
        for _ in range(m):
            res = self.addition(res, n)
        return res

    def division(self, n: int, m: int):              # -> (quotient, reste)
        # TODO (E4.3)
        if m == 0:
            raise ZeroDivisionError()
        quotient = 0
        reste = n
        while reste >= m:
            reste = self.soustraction(reste, m)
            quotient = self.addition(quotient, 1)
        return quotient, reste

    def chainer(self, v0: int, ops: list) -> int:
        # TODO (E4.3)
        acc = v0
        for op, val in ops:
            if op == "+":
                acc = self.addition(acc, val)
            elif op == "-":
                acc = self.soustraction(acc, val)
            elif op == "*":
                acc = self.multiplication(acc, val)
            elif op == "/":
                acc, _ = self.division(acc, val)
        return acc
