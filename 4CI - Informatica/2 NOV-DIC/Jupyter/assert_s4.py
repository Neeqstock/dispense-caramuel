"""Verifiche degli esercizi: usate dai notebook, non da modificare."""

from assert_utils import controlla as _controlla, verifica as _verifica


def _test_4_1(goblin):
    _controlla(goblin, {'nome': 'Goblin', 'vita': 20, 'oro': 5}, 'goblin')
    _controlla(len(goblin), 3, 'len(goblin)')
    _controlla(goblin, 'attacco', 'goblin', confronto='non contiene')
    print("✅ 4.1 superato")


def _test_4_2(ha_zaino, oro_di):
    _controlla(oro_di({'nome': 'Aria', 'oro': 12}), 12, "oro_di({'nome': 'Aria', 'oro': 12})")
    _controlla(oro_di({'nome': 'Aria'}), 0, "oro_di({'nome': 'Aria'})", 'chiave mancante: 0, non KeyError')
    _controlla(oro_di({}), 0, 'oro_di({})')
    _controlla(ha_zaino({'zaino': []}), True, "ha_zaino({'zaino': []})", 'anche uno zaino vuoto esiste come chiave', confronto='is')
    _controlla(ha_zaino({'nome': 'Kofi'}), False, "ha_zaino({'nome': 'Kofi'})", confronto='is')
    print("✅ 4.2 superato")


def _test_4_3(conta_mostri):
    _controlla(conta_mostri(['goblin', 'ragno', 'goblin']), {'goblin': 2, 'ragno': 1}, "conta_mostri(['goblin', 'ragno', 'goblin'])")
    _controlla(conta_mostri([]), {}, 'conta_mostri([])', 'caso limite: lista vuota')
    _controlla(conta_mostri(['drago']), {'drago': 1}, "conta_mostri(['drago'])")
    _controlla(conta_mostri(['a', 'b', 'a', 'b', 'a']), {'a': 3, 'b': 2}, "conta_mostri(['a', 'b', 'a', 'b', 'a'])")
    _controlla(conta_mostri(list('abracadabra')), {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}, "conta_mostri(list('abracadabra'))")
    print("✅ 4.3 superato")


def _test_4_4(aggiungi_oggetto, totale_oggetti, usa_oggetto):
    inv = {"pozione": 3, "freccia": 20}
    aggiungi_oggetto(inv, "chiave")
    aggiungi_oggetto(inv, "freccia", 5)
    _controlla(inv, {'pozione': 3, 'freccia': 25, 'chiave': 1}, 'inventario dopo le due chiamate ad aggiungi_oggetto')
    _controlla(totale_oggetti(inv), 29, 'totale_oggetti(inv)')

    _controlla(usa_oggetto(inv, 'pozione'), True, "usa_oggetto(inv, 'pozione')", confronto='is')
    _controlla(inv['pozione'], 2, "inv['pozione']")
    _controlla(usa_oggetto(inv, 'chiave'), True, "usa_oggetto(inv, 'chiave')", confronto='is')
    _controlla(inv, 'chiave', "inventario dopo usa_oggetto(inv, 'chiave')", 'a quantità 0 la chiave deve sparire', confronto='non contiene')
    _controlla(usa_oggetto(inv, 'chiave'), False, "usa_oggetto(inv, 'chiave')", "non ce n'è più", confronto='is')
    _controlla(usa_oggetto(inv, 'drago in scatola'), False, "usa_oggetto(inv, 'drago in scatola')", confronto='is')
    _controlla(totale_oggetti(inv), 27, 'totale_oggetti(inv)')
    _controlla(totale_oggetti({}), 0, 'totale_oggetti({})')
    print("✅ 4.4 superato")


def _test_4_5(cerca, deboli, nuovo_bestiario, piu_pericoloso, vita_totale):
    b = nuovo_bestiario()
    _controlla(vita_totale(b), 375, 'vita_totale(b)')
    _controlla(vita_totale([]), 0, 'vita_totale([])')
    _controlla(cerca(b, 'Scheletro'), {'nome': 'Scheletro', 'vita': 45, 'attacco': 6}, "cerca(b, 'Scheletro')")
    _controlla(cerca(b, 'Beholder'), None, "cerca(b, 'Beholder')", confronto='is')
    _controlla(piu_pericoloso(b)['nome'], 'Drago', "piu_pericoloso(b)['nome']")
    _controlla(deboli(b, 46), ['Goblin', 'Scheletro'], 'deboli(b, 46)')
    _controlla(deboli(b, 30), [], 'deboli(b, 30)', "soglia esclusa: 'minore di', non 'minore o uguale'")

    # Frecce: cerca() restituisce proprio il dizionario del bestiario, non una copia
    goblin = cerca(b, "Goblin")
    goblin["vita"] -= 10
    _controlla(b[0]['vita'], 20, "b[0]['vita']", 'il goblin ferito resta ferito nel bestiario')
    _controlla(vita_totale(b), 365, 'vita_totale(b)')
    print("✅ 4.5 superato")


def _test_4_6(schedario):
    _controlla(schedario(['albero', 'Ape', 'barca']), {'a': ['albero', 'Ape'], 'b': ['barca']}, "schedario(['albero', 'Ape', 'barca'])")
    _controlla(schedario([]), {}, 'schedario([])')
    s = schedario(["drago", "dado", "Dungeon", "elfo"])
    _controlla(s['d'], ['drago', 'dado', 'Dungeon'], "s['d']")
    _controlla(list(s.keys()), ['d', 'e'], 'list(s.keys())', "le chiavi seguono l'ordine di inserimento")
    _controlla(len(schedario(['x', 'x', 'x'])['x']), 3, "len(schedario(['x', 'x', 'x'])['x'])", 'i doppioni restano')
    print("✅ 4.6 superato")


def _test_4_7(ha_oggetto, raccogli, riga_dell_eroe):
    eroe = {"nome": "Aria", "vita": 100, "zaino": ["spada", "torcia"], "posizione": (1, 1)}
    _controlla(ha_oggetto(eroe, 'spada'), True, "ha_oggetto(eroe, 'spada')", confronto='is')
    _controlla(ha_oggetto(eroe, 'pozione'), False, "ha_oggetto(eroe, 'pozione')", confronto='is')
    raccogli(eroe, "pozione")
    _controlla(eroe['zaino'], ['spada', 'torcia', 'pozione'], "eroe['zaino'] dopo raccogli(eroe, 'pozione')")
    _controlla(ha_oggetto(eroe, 'pozione'), True, "ha_oggetto(eroe, 'pozione')", confronto='is')
    _controlla(riga_dell_eroe(eroe), 1, 'riga_dell_eroe(eroe)')
    eroe["posizione"] = (3, 2)         # la tupla non si modifica: si sostituisce
    _controlla(riga_dell_eroe(eroe), 3, 'riga_dell_eroe(eroe)')
    print("✅ 4.7 superato")


def _test_4_8(scelta_a, scelta_b, scelta_c, scelta_d, scelta_e):
    _controlla(scelta_a, 'dizionario', 'scelta_a', 'a) si cerca per nome, non per posizione')
    _controlla(scelta_b, 'lista di liste', 'scelta_b', 'b) una griglia')
    _controlla(scelta_c, 'lista di dizionari', 'scelta_c', 'c) tante cose con gli stessi campi')
    _controlla(scelta_d, 'lista', 'scelta_d', "d) conta l'ordine")
    _controlla(scelta_e, 'dizionario', 'scelta_e', 'e) la chiave è il giocatore, il valore le vittorie')
    print("✅ 4.8 superato")


def _test_4_9(err_a, err_b, err_c, err_d, err_e, err_f):
    _controlla(err_a, 'IndexError', 'err_a', 'a) lo zaino ha caselle 0, 1, 2')
    _controlla(err_b, 'KeyError', 'err_b', 'b) maiuscole e minuscole sono chiavi diverse')
    _controlla(err_c, 'nessuno', 'err_c', 'c) get restituisce None')
    _controlla(err_d, 'TypeError', 'err_d', 'd) i testi sono immutabili')
    _controlla(err_e, 'UnboundLocalError', 'err_e')
    _controlla(err_f, 'TypeError', 'err_f', "f) unhashable type: 'list'")
    print("✅ 4.9 superato")


_TEST = {
    "4.1": (_test_4_1, ('goblin',)),
    "4.2": (_test_4_2, ('ha_zaino', 'oro_di')),
    "4.3": (_test_4_3, ('conta_mostri',)),
    "4.4": (_test_4_4, ('aggiungi_oggetto', 'totale_oggetti', 'usa_oggetto')),
    "4.5": (_test_4_5, ('cerca', 'deboli', 'nuovo_bestiario', 'piu_pericoloso', 'vita_totale')),
    "4.6": (_test_4_6, ('schedario',)),
    "4.7": (_test_4_7, ('ha_oggetto', 'raccogli', 'riga_dell_eroe')),
    "4.8": (_test_4_8, ('scelta_a', 'scelta_b', 'scelta_c', 'scelta_d', 'scelta_e')),
    "4.9": (_test_4_9, ('err_a', 'err_b', 'err_c', 'err_d', 'err_e', 'err_f')),
}


def verifica(numero, namespace):
    """Esegue i test con messaggi leggibili su valori ed errori."""
    return _verifica(numero, namespace, _TEST)
