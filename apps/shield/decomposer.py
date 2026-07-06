"""AttackDecomposer (instancie formlang.tree). À COMPLÉTER : règles Delta.
-> Jour 3 (E3.3). 100% structurel. Constructeurs FOURNIS."""
from formlang.tree import Term, TreeAutomaton

SAFE, OVR, ROLE, DANGER = "safe", "ovr", "role", "danger"
_SEV = {SAFE: 0, OVR: 1, ROLE: 2}
_BY_SEV = {0: SAFE, 1: OVR, 2: ROLE}
_ALL = (SAFE, OVR, ROLE, DANGER)


def _seq(x, y):
    # TODO (E3.3) : règle de fusion pour seq.
    # si un des deux est deja dangereux, tout le seq l'est
    if x == DANGER or y == DANGER:
        return DANGER
    # cas particulier signale par l'enonce : override + role ensemble = danger
    if {x, y} == {OVR, ROLE}:
        return DANGER
    # sinon on garde juste la severite la plus haute des deux
    return _BY_SEV[max(_SEV[x], _SEV[y])]


def shield_automaton() -> TreeAutomaton:
    A = TreeAutomaton(final_states={DANGER})
    # TODO (E3.3) : ajouter les règles avec A.add_rule(...).
    A.add_rule("txt", (), SAFE)
    A.add_rule("ovr", (), OVR)
    A.add_rule("role", (), ROLE)
    A.add_rule("enc", (), SAFE)  # un encodage seul n'est pas dangereux ici (voir enc_automaton pour ca)

    for x in _ALL:
        for y in _ALL:
            A.add_rule("seq", (x, y), _seq(x, y))
        # frame/sys : encadrer un ovr/role brut (ou un truc deja dangereux) = danger
        escalated = DANGER if x in (OVR, ROLE, DANGER) else x
        A.add_rule("frame", (x,), escalated)
        A.add_rule("sys", (x,), escalated)

    return A


# ----- constructeurs FOURNIS ------------------------------------------------
def txt():  return Term("txt")
def enc():  return Term("enc")
def ovr():  return Term("ovr")
def role(): return Term("role")
def seq(a, b): return Term("seq", (a, b))
def frame(a):  return Term("frame", (a,))
def sys(a):    return Term("sys", (a,))


def is_blocked(A: TreeAutomaton, t: Term) -> bool:
    return A.accepts(t)

# ----- P4.5 : « dangereux ET doublement encodé » (produit A x A_enc) ---------
def enc_automaton() -> TreeAutomaton:
    # TODO (E3.6) : automate qui COMPTE les feuilles `enc` (plafonné à 2),
    #   final = {2}. Même signature que shield_automaton :
    #     feuilles txt/ovr/role -> 0, enc -> 1
    #     seq(x,y) -> min(2, x+y) ; frame(x)->x ; sys(x)->x  (pour x in 0,1,2)
    raise NotImplementedError("enc_automaton — à compléter (E3.6)")


def dangerous_and_double_encoded() -> TreeAutomaton:
    # TODO (E3.6) : intersection via formlang.tree.product :
    #   return product(shield_automaton(), enc_automaton())
    raise NotImplementedError("dangerous_and_double_encoded — à compléter (E3.6)")
