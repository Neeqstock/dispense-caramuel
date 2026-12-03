"""Verifiche degli esercizi: usate dai notebook, non da modificare."""

from assert_utils import controlla as _controlla, verifica as _verifica


def _test_1_1(divisione_intera, divisione_vera, grido, incollati, potenza, resto, sommati):
    _controlla(divisione_vera, 3.5, 'divisione_vera')
    _controlla(divisione_intera, 3, 'divisione_intera', 'serve una divisione INTERA')
    _controlla(type(divisione_intera), int, 'type(divisione_intera)', 'serve una divisione INTERA', confronto='is')
    _controlla(resto, 1, 'resto')
    _controlla(potenza, 49, 'potenza')
    _controlla(incollati, '34', 'incollati')
    _controlla(sommati, 7, 'sommati')
    _controlla(type(sommati), int, 'type(sommati)', confronto='is')
    _controlla(grido, 'ciaociaociao', 'grido')
    print("✅ 1.1 superato")


def _test_1_2(nuova_forza, scheda_breve):
    _controlla(scheda_breve('Aria', 70), 'Aria ha 70 punti vita (70%)', "scheda_breve('Aria', 70)")
    _controlla(scheda_breve('Kofi', 5), 'Kofi ha 5 punti vita (5%)', "scheda_breve('Kofi', 5)")
    _controlla(nuova_forza('7', 2), 9, "nuova_forza('7', 2)")
    _controlla(type(nuova_forza('7', 2)), int, "type(nuova_forza('7', 2))", 'deve restituire un int, non un testo', confronto='is')
    _controlla(nuova_forza('10', 0), 10, "nuova_forza('10', 0)")
    print("✅ 1.2 superato")


def _test_1_3(menu, piatto, previsione_y, y):
    _controlla(previsione_y, y, 'previsione_y', 'controlla: la freccia di y si è spostata insieme a x?')
    _controlla(menu[0][1], 8.0, 'menu[0][1]')
    _controlla(menu[1][1], 6.0, 'menu[1][1]', 'il secondo piatto non doveva cambiare prezzo!')
    _controlla(menu[0], menu[1], 'menu[0]', 'sono ancora la stessa lista', confronto='is not')
    _controlla(piatto[1], 6.0, 'piatto[1]', "nemmeno l'originale doveva cambiare")
    print("✅ 1.3 superato")


def _test_1_4(media):
    _controlla(media(7, 3), 5, 'media(7, 3)', 'media(7, 3) deve valere 5')
    _controlla(media(6, 8), 7, 'media(6, 8)')
    _controlla(media(0, 0), 0, 'media(0, 0)')
    _controlla(media(1, 2), 1.5, 'media(1, 2)')
    print("✅ 1.4 superato")


def _test_1_5(errore_1, errore_2, errore_3, errore_4, errore_5, errore_6):
    _controlla(errore_1, 'TypeError', 'errore_1', '1) un testo non si sottrae: che tipo di errore è?')
    _controlla(errore_2, 'ValueError', 'errore_2', '2) il tipo è giusto (str), il contenuto no')
    _controlla(errore_3, 'NameError', 'errore_3')
    _controlla(errore_4, 'ZeroDivisionError', 'errore_4')
    _controlla(errore_5, 'SyntaxError', 'errore_5')
    _controlla(errore_6, 'nessuno', 'errore_6', '6) moltiplicare un testo per un numero è lecito!')
    print("✅ 1.5 superato")


_TEST = {
    "1.1": (_test_1_1, ('divisione_intera', 'divisione_vera', 'grido', 'incollati', 'potenza', 'resto', 'sommati')),
    "1.2": (_test_1_2, ('nuova_forza', 'scheda_breve')),
    "1.3": (_test_1_3, ('menu', 'piatto', 'previsione_y', 'y')),
    "1.4": (_test_1_4, ('media',)),
    "1.5": (_test_1_5, ('errore_1', 'errore_2', 'errore_3', 'errore_4', 'errore_5', 'errore_6')),
}


def verifica(numero, namespace):
    """Esegue i test con messaggi leggibili su valori ed errori."""
    return _verifica(numero, namespace, _TEST)
