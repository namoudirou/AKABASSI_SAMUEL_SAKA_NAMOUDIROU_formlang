"""Pipeline intégrateur. À COMPLÉTER : assemblage.  -> Jour 5 (E5.1)."""
from __future__ import annotations
import argparse

from apps.shield.normalizer import leet_normalize
from apps.shield.detector import contains_or
from apps.shield.delimiters import well_parenthesized
from apps.morpho.automaton import morpho_automaton, classify
from apps.morpho.discover import discover, segment_to_tree
from apps.shield.decomposer import (
    shield_automaton, is_blocked, txt, ovr, role, seq, frame, sys,
)


def analyze_word(raw: str) -> dict:
    # TODO (E5.1) : normaliser (FST) puis détecter 'or' (AFD) puis délimiteurs (PDA).
    normalized = leet_normalize(raw)
    has_or = contains_or(normalized)
    valid_delimiters = well_parenthesized(normalized)
    
    return {
        "normalisé(FST)": normalized,
        "facteur_or(AFD)": has_or,
        "délimiteurs_ok(PDA)": valid_delimiters
    }


def analyze_morpho(word: str, vocab: set) -> dict:
    # TODO (E5.1) : discover(PRE/SUF) -> segment_to_tree -> classify(BUTA).
    prefixes = discover(vocab, prefix_side=True)
    suffixes = discover(vocab, prefix_side=False)
    
    tree = segment_to_tree(word, prefixes, suffixes)
    
    A = morpho_automaton()
    verdict = classify(A, tree)
    
    return {
        "arbre": tree,
        "classe(BUTA)": verdict
    }


def demo_shield() -> list:
    # FOURNI
    A = shield_automaton()
    cases = {
        "seq(txt,txt)": seq(txt(), txt()),
        "role (isolé)": role(),
        "sys(role)": sys(role()),
        "seq(frame(ovr),txt)": seq(frame(ovr()), txt()),
        "sys(seq(txt,frame(role)))": sys(seq(txt(), frame(role()))),
    }
    return [(name, is_blocked(A, t)) for name, t in cases.items()]


def pretty_tree(t, indent: int = 0) -> str:
    """Affiche un Term sous forme d'arbre indente, lisible.
    Ex: word
          prefixes
            prefix(mu)
            nil
          rest
            root(fafak)
            nil
    """
    pad = "  " * indent
    label_part = f"({t.label})" if t.label is not None else ""
    lines = [f"{pad}{t.symbol}{label_part}"]
    for child in t.children:
        lines.append(pretty_tree(child, indent + 1))
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="Pipeline formlang")
    p.add_argument("--word")
    p.add_argument("--morpho")
    args = p.parse_args(argv)
    if args.word:
        for k, v in analyze_word(args.word).items():
            print(f"{k:>22} : {v}")
    if args.morpho:
        from apps.morpho.corpora import corpus_A, corpus_B
        vocab = set(corpus_A()) | set(corpus_B())
        result = analyze_morpho(args.morpho, vocab)
        print(f"classe(BUTA) : {result['classe(BUTA)']}")
        print("arbre :")
        print(pretty_tree(result["arbre"]))
    if not args.word and not args.morpho:
        print("== démo Shield (AttackDecomposer) ==")
        for name, blocked in demo_shield():
            print(f"  {'BLOQUÉ ' if blocked else 'OK     '} {name}")


if __name__ == "__main__":
    main()
