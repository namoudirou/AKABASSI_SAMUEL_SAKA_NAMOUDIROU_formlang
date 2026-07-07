"""Classes de Myhill-Nerode (approx. sur suffixes témoins). À COMPLÉTER.
-> Jour 5 (E5.3)."""
from __future__ import annotations


def nerode_classes(accepts, words, suffixes):
    # TODO (E5.3) : regrouper words par signature
    #   sig(w) = tuple(accepts(w + s) for s in suffixes)
    classes = {}
    for w in words:
        signature = tuple(accepts(w + s) for s in suffixes)
        if signature not in classes:
            classes[signature] = []
        classes[signature].append(w)
    
    return list(classes.values())


def equivalent(u, v, accepts, suffixes) -> bool:
    # FOURNI
    return all(accepts(u + s) == accepts(v + s) for s in suffixes)
