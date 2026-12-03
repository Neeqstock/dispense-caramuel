"""Verifiche degli esercizi: usate dai notebook, non da modificare."""

from assert_utils import controlla as _controlla, verifica as _verifica


def _test_3_1(tolto, zaino):
    _controlla(tolto, 'corda', 'tolto', "pop() restituisce l'elemento tolto: salvalo in 'tolto'")
    _controlla(zaino, ['pagnotta', 'mappa', 'torcia'], 'zaino')
    _controlla(zaino, 'corda', 'zaino dopo pop()', confronto='non contiene')
    print("✅ 3.1 superato")


def _test_3_2(al_contrario, alfabeto, centro, iniziale_e_fine, primi_tre, senza_ultimo, ultimi_due, uno_su_due):
    _controlla(primi_tre, ['a', 'b', 'c'], 'primi_tre')
    _controlla(ultimi_due, ['f', 'g'], 'ultimi_due')
    _controlla(centro, ['c', 'd', 'e'], 'centro')
    _controlla(al_contrario, ['g', 'f', 'e', 'd', 'c', 'b', 'a'], 'al_contrario')
    _controlla(uno_su_due, ['a', 'c', 'e', 'g'], 'uno_su_due')
    _controlla(senza_ultimo, ['a', 'b', 'c', 'd', 'e', 'f'], 'senza_ultimo')
    _controlla(iniziale_e_fine, 'don', 'iniziale_e_fine')
    _controlla(alfabeto, ['a', 'b', 'c', 'd', 'e', 'f', 'g'], 'alfabeto', 'lo slicing non modifica la lista originale')
    print("✅ 3.2 superato")


def _test_3_3(ordina_decrescente, piu_forte):
    _controlla(piu_forte([8, 12, 5, 9]), 12, 'piu_forte([8, 12, 5, 9])')
    _controlla(piu_forte([5]), 5, 'piu_forte([5])', 'caso limite: un solo elemento')
    _controlla(piu_forte([-3, -1, -7]), -1, 'piu_forte([-3, -1, -7])', 'caso limite: tutti negativi')

    d = [3, 1, 2]
    _controlla(ordina_decrescente(d), [3, 2, 1], 'ordina_decrescente(d)')
    _controlla(d, [3, 1, 2], 'lista d dopo ordina_decrescente(d)', 'la lista originale non va modificata (sorted, non sort)')
    _controlla(ordina_decrescente([]), [], 'ordina_decrescente([])')
    print("✅ 3.3 superato")


def _test_3_4(copia_con):
    zaino_aria = ["spada", "pozione"]
    zaino_kofi = copia_con(zaino_aria, "torcia")
    _controlla(zaino_kofi, ['spada', 'pozione', 'torcia'], "risultato di copia_con(zaino_aria, 'torcia')")
    _controlla(zaino_aria, ['spada', 'pozione'], 'zaino_aria', 'lo zaino di Aria non doveva cambiare!')
    _controlla(zaino_kofi, zaino_aria, 'zaino_kofi', confronto='is not')
    _controlla(copia_con([], 'pane'), ['pane'], "copia_con([], 'pane')")
    print("✅ 3.4 superato")


def _test_3_5(conta_simbolo, mappa_in_testo, nuova_mappa, trova):
    m = nuova_mappa()
    _controlla(conta_simbolo(m, '#'), 17, "conta_simbolo(m, '#')")
    _controlla(conta_simbolo(m, '$'), 1, "conta_simbolo(m, '$')")
    _controlla(conta_simbolo(m, 'X'), 0, "conta_simbolo(m, 'X')")
    _controlla(trova(m, '@'), (1, 1), "trova(m, '@')")
    _controlla(trova(m, '$'), (2, 4), "trova(m, '$')")
    _controlla(trova(m, 'X'), None, "trova(m, 'X')", "se il simbolo non c'è: None", confronto='is')
    _controlla(mappa_in_testo(m), '######\n#@..M#\n#.#.$#\n######', 'mappa_in_testo(m)')
    print("✅ 3.5 superato")


def _test_3_6(conta_simbolo, muovi, nuova_mappa, trova):
    m = nuova_mappa()
    _controlla(muovi(m, 'destra'), True, "muovi(m, 'destra')", confronto='is')
    _controlla(m[1], ['#', '.', '@', '.', 'M', '#'], "m[1] dopo muovi(m, 'destra')", 'la @ deve aver fatto un passo a destra')

    m = nuova_mappa()
    _controlla(muovi(m, 'su'), False, "muovi(m, 'su')", "sopra l'eroe c'è un muro", confronto='is')
    _controlla(m, nuova_mappa(), 'm', 'contro un muro la mappa non cambia')

    # Un percorso intero verso il tesoro: giù, poi blocco a destra (muro), poi la strada lunga
    m = nuova_mappa()
    _controlla(muovi(m, 'giu'), True, "muovi(m, 'giu')", confronto='is')
    _controlla(trova(m, '@'), (2, 1), "trova(m, '@')")
    _controlla(muovi(m, 'destra'), False, "muovi(m, 'destra')", "in (2, 2) c'è un muro", confronto='is')
    _controlla(muovi(m, 'su'), True, "muovi(m, 'su')", confronto='is')
    _controlla(muovi(m, 'destra'), True, "muovi(m, 'destra')", confronto='is')
    _controlla(muovi(m, 'destra'), True, "muovi(m, 'destra')", confronto='is')
    _controlla(trova(m, '@'), (1, 3), "trova(m, '@')")
    _controlla(muovi(m, 'giu'), True, "muovi(m, 'giu')", confronto='is')
    _controlla(muovi(m, 'destra'), True, "muovi(m, 'destra')", confronto='is')
    _controlla(trova(m, '@'), (2, 4), "trova(m, '@')", "l'eroe è sul tesoro")
    _controlla(conta_simbolo(m, '$'), 0, "conta_simbolo(m, '$')", 'camminare sul tesoro lo raccoglie (lo sovrascrive)')
    _controlla(conta_simbolo(m, '@'), 1, "conta_simbolo(m, '@')", 'deve esistere una sola @')
    print("✅ 3.6 superato")


def _test_3_7(crea_griglia):
    g = crea_griglia(3, 4, ".")
    _controlla(len(g), 3, 'len(g)')
    _controlla(len(g[0]), 4, 'len(g[0])')
    _controlla(g, [['.', '.', '.', '.']] * 3, "risultato di crea_griglia(3, 4, '.')")
    g[0][0] = "@"
    _controlla(g[1][0], '.', "crea_griglia: g[1][0] dopo g[0][0] = '@'", 'se fallisce: le righe sono tre frecce verso la stessa lista')
    _controlla(g[2][0], '.', 'g[2][0]')
    _controlla(g[0], g[1], 'g[0]', confronto='is not')
    _controlla(crea_griglia(0, 5, 'x'), [], "crea_griglia(0, 5, 'x')", 'caso limite: nessuna riga')
    print("✅ 3.7 superato")


_TEST = {
    "3.1": (_test_3_1, ('tolto', 'zaino')),
    "3.2": (_test_3_2, ('al_contrario', 'alfabeto', 'centro', 'iniziale_e_fine', 'primi_tre', 'senza_ultimo', 'ultimi_due', 'uno_su_due')),
    "3.3": (_test_3_3, ('ordina_decrescente', 'piu_forte')),
    "3.4": (_test_3_4, ('copia_con',)),
    "3.5": (_test_3_5, ('conta_simbolo', 'mappa_in_testo', 'nuova_mappa', 'trova')),
    "3.6": (_test_3_6, ('conta_simbolo', 'muovi', 'nuova_mappa', 'trova')),
    "3.7": (_test_3_7, ('crea_griglia',)),
}


def verifica(numero, namespace):
    """Esegue i test con messaggi leggibili su valori ed errori."""
    return _verifica(numero, namespace, _TEST)
