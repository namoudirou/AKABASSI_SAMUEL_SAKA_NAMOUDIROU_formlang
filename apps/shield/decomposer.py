"""AttackDecomposer (instancie formlang.tree). À COMPLÉTER : règles Delta.
-> Jour 3 (E3.3). 100% structurel. Constructeurs FOURNIS."""
from formlang.tree import Term, TreeAutomaton, product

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
    # TODO (E3.6)
    A = TreeAutomaton(final_states={2})

    A.add_rule("txt", (), 0)
    A.add_rule("ovr", (), 0)
    A.add_rule("role", (), 0)
    A.add_rule("enc", (), 1)

    for x in (0, 1, 2):
        for y in (0, 1, 2):
            A.add_rule("seq", (x, y), min(2, x + y))  # on plafonne a 2
        A.add_rule("frame", (x,), x)  # frame/sys ne changent rien au compte
        A.add_rule("sys", (x,), x)

    return A


def dangerous_and_double_encoded() -> TreeAutomaton:
    # TODO (E3.6)
    return product(shield_automaton(), enc_automaton())
