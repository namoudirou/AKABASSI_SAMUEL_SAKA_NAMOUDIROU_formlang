from apps.hashcons.store import CompactStore
from apps.morpho.discover import discover, segment_to_tree
from apps.morpho.corpora import corpus_A

def  hash_consing_10000_mots():

    store = CompactStore()
    vocab = set(corpus_A())
    prefixes = discover(vocab, prefix_side=True)
    suffixes = discover(vocab, prefix_side=False)
    
    mots_test = list(vocab) * (10000 // len(vocab) + 1)
    mots_test = mots_test[:10000] 
    
    for w in mots_test:
        tree = segment_to_tree(w, prefixes, suffixes)
        store.intern(tree)
    
    return store

