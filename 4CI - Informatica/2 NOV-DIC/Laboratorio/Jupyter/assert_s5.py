"""Verifiche degli esercizi: usate dai notebook, non da modificare."""

from assert_utils import controlla as _controlla, verifica as _verifica


def _test_5_1(VITA_MASSIMA, cura, subisci_danno):
    _controlla(VITA_MASSIMA, 100, 'VITA_MASSIMA')
    _controlla(subisci_danno(100, 30), 70, 'subisci_danno(100, 30)')
    _controlla(subisci_danno(10, 30), 0, 'subisci_danno(10, 30)', 'caso limite: mai sotto zero')
    _controlla(subisci_danno(50, 0), 50, 'subisci_danno(50, 0)', 'caso limite: danno nullo')
    _controlla(subisci_danno(30, 30), 0, 'subisci_danno(30, 30)', 'caso limite: danno uguale alla vita')
    _controlla(cura(50, 30), 80, 'cura(50, 30)')
    _controlla(cura(90, 30), 100, 'cura(90, 30)', 'caso limite: mai sopra il massimo')
    _controlla(cura(100, 30), 100, 'cura(100, 30)', 'caso limite: già al massimo')
    _controlla(cura(40, 0), 40, 'cura(40, 0)')
    _controlla(subisci_danno.__doc__, True, 'subisci_danno.__doc__', 'manca una docstring', confronto='vero')
    _controlla(cura.__doc__, True, 'cura.__doc__', 'manca una docstring', confronto='vero')
    print("✅ 5.1 superato")


def _test_5_2(bonus_critico, collauda, mutante_1, mutante_2, mutante_3):
    # --- Controllore (non modificare): usa try/except, che vedremo più avanti ---
    collauda(bonus_critico)         # la versione corretta DEVE passare tutti i tuoi assert

    sopravvissuti = []
    for nome, mutante in [("mutante_1", mutante_1), ("mutante_2", mutante_2), ("mutante_3", mutante_3)]:
        try:
            collauda(mutante)
            sopravvissuti.append(nome)      # nessun assert è fallito: il bug è sfuggito!
        except AssertionError:
            pass                            # bug scoperto

    _controlla(sopravvissuti, [], 'collauda: mutanti non scoperti dai tuoi assert', 'Aggiungi test che scoprano i bug dei mutanti elencati.')
    print("✅ 5.2 superato: tutti i mutanti eliminati 🧟🗡️")


def _test_5_3(combatti):
    def dado_tre():
        return 3

    def dado_uno():
        return 1

    # Aria (forza 7, dado 3 -> danno 10) contro un Goblin da 30 vita, attacco 4:
    # t1 goblin 20, Aria 96 | t2 goblin 10, Aria 92 | t3 goblin 0 (non contrattacca)
    aria = {"nome": "Aria", "vita": 100, "forza": 7}
    goblin = {"nome": "Goblin", "vita": 30, "attacco": 4}
    _controlla(combatti(aria, goblin, dado_tre), True, 'combatti(aria, goblin, dado_tre)', confronto='is')
    _controlla(goblin['vita'], 0, "goblin['vita']", 'il goblin non deve scendere sotto zero')
    _controlla(aria['vita'], 92, "aria['vita']", 'il goblin morto non contrattacca')

    # Un eroe debole (forza 1, dado 1 -> danno 2) con 5 di vita perde:
    # t1 goblin 28, eroe 1 | t2 goblin 26, eroe 0
    debole = {"nome": "Pip", "vita": 5, "forza": 1}
    goblin = {"nome": "Goblin", "vita": 30, "attacco": 4}
    _controlla(combatti(debole, goblin, dado_uno), False, 'combatti(debole, goblin, dado_uno)', confronto='is')
    _controlla(debole['vita'], 0, "debole['vita']", "la vita dell'eroe non scende sotto zero")
    _controlla(goblin['vita'], 26, "goblin['vita']")

    # Mostro già morto: nessun giro di combattimento
    aria = {"nome": "Aria", "vita": 100, "forza": 7}
    cadavere = {"nome": "Ossa", "vita": 0, "attacco": 99}
    _controlla(combatti(aria, cadavere, dado_tre), True, 'combatti(aria, cadavere, dado_tre)', confronto='is')
    _controlla(aria['vita'], 100, "aria['vita']")

    # Con il dado vero (parametro predefinito) non prevediamo il numero, ma l'esito sì:
    eroe_forte = {"nome": "Eracle", "vita": 100, "forza": 50}
    _controlla(combatti(eroe_forte, {'nome': 'Topo', 'vita': 10, 'attacco': 1}), True, "combatti(eroe_forte, {'nome': 'Topo', 'vita': 10, 'attacco': 1})", confronto='is')
    print("✅ 5.3 superato")


def _test_5_4(esegui_comandi):
    def dado_tre():
        return 3


    def dado_uno():
        return 1


    def nuova_partita():
        eroe = {"nome": "Aria", "vita": 100, "forza": 7, "zaino": ["pozione"]}
        bestiario = [
            {"nome": "Goblin", "vita": 30, "attacco": 4},
            {"nome": "Scheletro", "vita": 45, "attacco": 6},
        ]
        return eroe, bestiario

    # --- Una partita intera (dado sempre 3: danno 10 a ogni colpo) ---
    eroe, bestiario = nuova_partita()
    registro = esegui_comandi(eroe, bestiario, ["1", "2", "3", "2", "2", "0"], tira=dado_tre)
    _controlla(registro, [
        "Aria: vita 100, zaino ['pozione']",
        "Goblin sconfitto! Vita di Aria: 92",
        "Glu glu. Vita: 100",
        "Scheletro sconfitto! Vita di Aria: 76",
        "Il dungeon è vuoto: hai vinto!",       # qui il gioco finisce: lo "0" finale non viene eseguito
    ], 'esegui_comandi: registro della partita intera')
    _controlla(bestiario, [], 'bestiario', 'i mostri sconfitti vengono tolti dal bestiario')

    # --- Scelte strane e zaino vuoto ---
    eroe, bestiario = nuova_partita()
    registro = esegui_comandi(eroe, bestiario, ["9", "3", "3", "uno", "0", "1"], tira=dado_tre)
    _controlla(registro, [
        "Scelta non valida.",
        "Glu glu. Vita: 100",                  # a 100 di vita la cura non supera il massimo
        "Lo zaino non ha pozioni.",
        "Scelta non valida.",                  # "uno" è un testo diverso da "1"
        "Alla prossima!",
    ], 'esegui_comandi: registro con scelte non valide e zaino vuoto')
    _controlla(eroe['zaino'], [], "eroe['zaino']")
    _controlla(len(bestiario), 2, 'len(bestiario)', 'nessun combattimento: il bestiario è intatto')

    # --- Game over: il gioco si ferma e il resto dei comandi viene ignorato ---
    debole = {"nome": "Pip", "vita": 5, "forza": 1, "zaino": []}
    bestiario = [{"nome": "Goblin", "vita": 30, "attacco": 4}]
    registro = esegui_comandi(debole, bestiario, ["2", "1", "1"], tira=dado_uno)
    _controlla(registro, ['Goblin ha vinto. Game over.'], 'esegui_comandi: registro dopo il game over')
    _controlla(debole['vita'], 0, "debole['vita']")

    # --- Nessun comando, nessun messaggio ---
    eroe, bestiario = nuova_partita()
    _controlla(esegui_comandi(eroe, bestiario, []), [], 'esegui_comandi(eroe, bestiario, [])')
    print("✅ 5.4 superato")


_TEST = {
    "5.1": (_test_5_1, ('VITA_MASSIMA', 'cura', 'subisci_danno')),
    "5.2": (_test_5_2, ('bonus_critico', 'collauda', 'mutante_1', 'mutante_2', 'mutante_3')),
    "5.3": (_test_5_3, ('combatti',)),
    "5.4": (_test_5_4, ('esegui_comandi',)),
}


def verifica(numero, namespace):
    """Esegue i test con messaggi leggibili su valori ed errori."""
    return _verifica(numero, namespace, _TEST)
