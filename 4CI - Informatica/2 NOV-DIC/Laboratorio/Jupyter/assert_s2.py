"""Verifiche degli esercizi: usate dai notebook, non da modificare."""

from assert_utils import controlla as _controlla, verifica as _verifica


def _test_2_1(danno_subito):
    _controlla(danno_subito(7), 5, 'danno_subito(7)', 'con armatura 2 predefinita')
    _controlla(danno_subito(7, armatura=5), 2, 'danno_subito(7, armatura=5)')
    _controlla(danno_subito(3, armatura=10), 0, 'danno_subito(3, armatura=10)', "caso limite: l'armatura supera il colpo")
    _controlla(danno_subito(0), 0, 'danno_subito(0)')
    print("✅ 2.1 superato")


def _test_2_2(pozione):
    _controlla(pozione(40), 55, 'pozione(40)', 'pozione(40) deve restituire 55')
    _controlla(pozione(0), 15, 'pozione(0)')

    vita = 40
    vita = pozione(vita)           # è il chiamante a spostare la freccia
    _controlla(vita, 55, 'vita dopo vita = pozione(40)')
    print("✅ 2.2 superato")


def _test_2_3(turni_necessari):
    _controlla(turni_necessari(30, 8), 4, 'turni_necessari(30, 8)', '30 -> 22 -> 14 -> 6 -> -2: quattro colpi')
    _controlla(turni_necessari(8, 8), 1, 'turni_necessari(8, 8)')
    _controlla(turni_necessari(1, 100), 1, 'turni_necessari(1, 100)')
    _controlla(turni_necessari(0, 8), 0, 'turni_necessari(0, 8)', 'caso limite: già morto, zero colpi')
    print("✅ 2.3 superato")


def _test_2_4(risolvi_turno):
    _controlla(risolvi_turno(100, 8, 8), 100, 'risolvi_turno(100, 8, 8)', 'il goblin è morto: non morde')
    _controlla(risolvi_turno(100, 30, 8), 96, 'risolvi_turno(100, 30, 8)', 'il goblin sopravvive e morde')
    _controlla(risolvi_turno(3, 30, 8), 0, 'risolvi_turno(3, 30, 8)', 'la vita non scende sotto zero')
    _controlla(risolvi_turno(100, 8, 0), 96, 'risolvi_turno(100, 8, 0)', 'danno nullo: il goblin sopravvive')
    _controlla(risolvi_turno(100, 1, 50), 100, 'risolvi_turno(100, 1, 50)', 'danno enorme: il goblin cade')
    print("✅ 2.4 superato")


def _test_2_5(porta):
    _controlla(porta(5), [
        "La porta resiste al tentativo 1",
        "La porta resiste al tentativo 3",
        "La porta si apre.",
    ], 'porta(5)')
    _controlla(porta(1), ['La porta si apre.'], 'porta(1)')
    _controlla(porta(7)[-1], 'La porta si apre.', 'porta(7)[-1]')
    # Con un numero pari il continue salta il controllo: la porta non si apre mai!
    _controlla(porta(4), 'La porta si apre.', 'porta(4)', 'i pari vengono saltati PRIMA del controllo', confronto='non contiene')
    _controlla(len(porta(4)), 4, 'len(porta(4))')
    print("✅ 2.5 superato")


def _test_2_6(conta_valori, tira_dado):
    # Dado truccato: restituisce i valori di una lista, uno alla volta (pop(0) toglie il primo)
    tiri_finti = [6, 2, 6, 6, 1]
    def dado_finto():
        return tiri_finti.pop(0)

    _controlla(conta_valori(dado_finto, 6, 5), 3, 'conta_valori(dado_finto, 6, 5)', 'nei tiri finti il 6 esce tre volte')

    # Dado vero: non prevediamo il numero esatto, ma l'intervallo sì
    for _ in range(500):
        _controlla(tira_dado(), (1, 6), 'tira_dado()', confronto='intervallo')
        _controlla(tira_dado(20), (1, 20), 'tira_dado(20)', confronto='intervallo')
    _controlla(tira_dado(1), 1, 'tira_dado(1)')
    from unittest.mock import patch
    with patch("random.randint", return_value=1) as casuale:
        _controlla(tira_dado(), 1, 'tira_dado()')
        casuale.assert_called_once_with(1, 6)
    with patch("random.randint", return_value=6) as casuale:
        _controlla(tira_dado(), 6, 'tira_dado()')
        casuale.assert_called_once_with(1, 6)
    _controlla(conta_valori(tira_dado, 7, 100), 0, 'conta_valori(tira_dado, 7, 100)', 'un d6 non fa mai 7')
    print("✅ 2.6 superato")


def _test_2_7(cura):
    _controlla(cura(100), 120, 'cura(100)')
    _controlla(cura(0), 20, 'cura(0)')

    vita = 100
    cura(vita)                  # il risultato non viene salvato: la freccia esterna non si muove
    _controlla(vita, 100, 'vita dopo cura(vita), senza assegnazione', 'una funzione con return non modifica la variabile esterna')
    vita = cura(vita)           # è il chiamante a spostare la freccia
    _controlla(vita, 120, 'vita dopo vita = cura(vita)')
    print("✅ 2.7 superato")


def _test_2_8(aggiungi):
    _controlla(aggiungi('spada'), ['spada'], "aggiungi('spada')")
    _controlla(aggiungi('pozione'), ['pozione'], "aggiungi('pozione')", 'lo zaino non deve ricordare le chiamate precedenti')

    mio = ["pane"]
    risultato = aggiungi("corda", mio)
    _controlla(risultato, ['pane', 'corda'], "risultato di aggiungi('corda', mio)")
    _controlla(risultato, mio, "risultato di aggiungi('corda', mio)", 'deve modificare proprio lo zaino ricevuto, non una copia', confronto='is')
    print("✅ 2.8 superato")


_TEST = {
    "2.1": (_test_2_1, ('danno_subito',)),
    "2.2": (_test_2_2, ('pozione',)),
    "2.3": (_test_2_3, ('turni_necessari',)),
    "2.4": (_test_2_4, ('risolvi_turno',)),
    "2.5": (_test_2_5, ('porta',)),
    "2.6": (_test_2_6, ('conta_valori', 'tira_dado')),
    "2.7": (_test_2_7, ('cura',)),
    "2.8": (_test_2_8, ('aggiungi',)),
}


def verifica(numero, namespace):
    """Esegue i test con messaggi leggibili su valori ed errori."""
    return _verifica(numero, namespace, _TEST)
