"""Construction de Thompson : regex simple -> NFA.  Bonus Jour 1.

Regex supportee : concatenation implicite, | (union), * (etoile), parentheses.
Pas de +, ?, classes de caracteres etc.
"""
from __future__ import annotations
from .nfa import NFA

_counter = 0

def _new_state():
    global _counter
    _counter += 1
    return f"t{_counter}"


class _Frag:
    """Petit bout d'automate : un point de depart, des transitions, un point d'arrivee."""
    def __init__(self, start, trans, accept):
        self.start = start
        self.trans = trans
        self.accept = accept


def _add(trans, s, sym, t):
    trans.setdefault((s, sym), set()).add(t)


def _literal(c):
    s, a = _new_state(), _new_state()
    trans = {}
    _add(trans, s, c, a)
    return _Frag(s, trans, a)


def _merge_trans(t1, t2):
    trans = {k: set(v) for k, v in t1.items()}
    for k, v in t2.items():
        trans.setdefault(k, set()).update(v)
    return trans


def _concat(f1, f2):
    trans = _merge_trans(f1.trans, f2.trans)
    _add(trans, f1.accept, "", f2.start)
    return _Frag(f1.start, trans, f2.accept)


def _union(f1, f2):
    s, a = _new_state(), _new_state()
    trans = _merge_trans(f1.trans, f2.trans)
    _add(trans, s, "", f1.start)
    _add(trans, s, "", f2.start)
    _add(trans, f1.accept, "", a)
    _add(trans, f2.accept, "", a)
    return _Frag(s, trans, a)


def _star(f):
    s, a = _new_state(), _new_state()
    trans = {k: set(v) for k, v in f.trans.items()}
    _add(trans, s, "", f.start)
    _add(trans, s, "", a)
    _add(trans, f.accept, "", f.start)
    _add(trans, f.accept, "", a)
    return _Frag(s, trans, a)


class _Parser:
    """Descente recursive simple. Grammaire :
    expr   = term ('|' term)*
    term   = factor+
    factor = atom '*'?
    atom   = char | '(' expr ')'
    """
    def __init__(self, s):
        self.s = s
        self.i = 0

    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else None

    def expr(self):
        f = self.term()
        while self.peek() == "|":
            self.i += 1
            f = _union(f, self.term())
        return f

    def term(self):
        f = None
        while self.peek() is not None and self.peek() not in "|)":
            nxt = self.factor()
            f = nxt if f is None else _concat(f, nxt)
        if f is None:
            raise ValueError("terme vide non supporte")
        return f

    def factor(self):
        f = self.atom()
        while self.peek() == "*":
            self.i += 1
            f = _star(f)
        return f

    def atom(self):
        c = self.peek()
        if c == "(":
            self.i += 1
            f = self.expr()
            if self.peek() != ")":
                raise ValueError("parenthese fermante manquante")
            self.i += 1
            return f
        self.i += 1
        return _literal(c)


def thompson(regex: str) -> NFA:
    """Construit un NFA (formlang.nfa.NFA) depuis une regex simple."""
    global _counter
    _counter = 0  # reset pour repartir a chaque appel sur des noms propres
    frag = _Parser(regex).parse() if hasattr(_Parser, "parse") else _Parser(regex).expr()
    alphabet = {c for c in regex if c not in "|*()"}
    return NFA(frag.trans, frag.start, {frag.accept}, alphabet)
