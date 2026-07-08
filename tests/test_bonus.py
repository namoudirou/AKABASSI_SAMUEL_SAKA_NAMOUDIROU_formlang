"""Tests des exercices bonus."""
from formlang.regex import thompson
from apps.shield.detector import contains_or
from formlang.cfg import cyk_accepts, balanced_cfg_cnf

from apps.hashcons.store import CompactStore
from apps.morpho.discover import discover, segment_to_tree
from apps.morpho.corpora import corpus_A

def test_thompson_equivalent_a_contains_or():
    # bonus jour 1 : la regex construite par Thompson doit accepter
    # exactement les memes mots que le detecteur AFD
    nfa = thompson("(a|o|r)*or(a|o|r)*")
    mots = ["aor", "ora", "aoa", "", "oar", "or", "aaor"]
    for w in mots:
        assert nfa.accepts(w) == contains_or(w), f"probleme sur {w!r}"


def test_cyk_reconnait_mots_equilibres():
    # bonus jour 2 : CYK sur la version CNF de la grammaire
    g = balanced_cfg_cnf()
    assert cyk_accepts(g, "[a]") is True
    assert cyk_accepts(g, "([])") is True
    assert cyk_accepts(g, "[a") is False
    assert cyk_accepts(g, "a]") is False


def test_bonus_hash_consing_10000_mots():
    # bonus jour 5 : mesure du hash-consing sur un grand nombre de mots
    store = CompactStore()
    vocab = set(corpus_A())
    prefixes = discover(vocab, prefix_side=True)
    suffixes = discover(vocab, prefix_side=False)
    
    mots_test = list(vocab) * (10000 // len(vocab) + 1)
    mots_test = mots_test[:10000] 
    
    for w in mots_test:
        tree = segment_to_tree(w, prefixes, suffixes)
        store.intern(tree)
        
    assert store.total_nodes() >= 10000, "Le store doit avoir traité au moins 10 000 nœuds."
    assert store.compression() > 0.0, "Le taux de compression doit être supérieur à 0 grâce au partage."
