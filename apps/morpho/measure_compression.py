"""Mesure du taux de compression du hash-consing sur differents corpus.
Sert a repondre a Q3.5 (rapport jour 3) avec de vrais chiffres.
A lancer avec : python -m apps.morpho.measure_compression
"""
from apps.morpho.automaton import build_word
from apps.hashcons.store import CompactStore
from apps.morpho.corpora import roots, PREFIXES_A, SUFFIXES_B


def terms_agglutinant_prefixant(n_roots=150):
    # comme corpus_A mais en Term direct (pas en string concatenée)
    # -> simule une langue agglutinante a préfixes (ex: bantou/swahili)
    terms = []
    for r in roots(n_roots):
        terms.append(build_word([], r, []))         # racine nue aussi présente
        for p in PREFIXES_A:
            terms.append(build_word([p], r, []))
    return terms


def terms_agglutinant_suffixant(n_roots=150):
    # comme corpus_B mais en Term -> simule une langue agglutinante a suffixes
    # (ex: turc/finnois : chaines de suffixes sur une même racine)
    terms = []
    for r in roots(n_roots):
        terms.append(build_word([], r, []))
        for s in SUFFIXES_B:
            terms.append(build_word([], r, [s]))
    return terms


def terms_isolant(n_roots=150):
    # baseline "langue isolante" (proche de l'anglais) : que des racines nues,
    # pas d'affixe du tout -> peu de structure a partager entre les mots
    return [build_word([], r, []) for r in roots(n_roots)]


def measure(name, terms):
    store = CompactStore()
    for t in terms:
        store.intern(t)
    total = store.total_nodes()
    uniq = store.unique_nodes()
    comp = store.compression()
    print(f"{name:25s} total={total:6d}  uniques={uniq:6d}  compression={comp:.3f}")


if __name__ == "__main__":
    measure("isolant (bareline)", terms_isolant())
    measure("agglutinant prefixant", terms_agglutinant_prefixant())
    measure("agglutinant suffixant", terms_agglutinant_suffixant())
