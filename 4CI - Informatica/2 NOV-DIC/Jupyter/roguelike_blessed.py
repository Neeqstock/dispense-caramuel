"""Mini roguelike da terminale per 4CI (S5) con libreria blessed.

Avvio da terminale (non dentro una cella Jupyter):
    python -m pip install blessed
    python roguelike_blessed.py
"""

VITA_MASSIMA = 100

MAPPA_BASE = [
    "###########",
    "#@..#....>#",
    "#.#.#.##..#",
    "#.#...#...#",
    "#...#...#.#",
    "###########",
]


def prossima_casella(riga, colonna, direzione):
    """Restituisce (riga, colonna) dopo un passo in una direzione cardinale."""
    if direzione == "su":
        return (riga - 1, colonna)
    if direzione == "giu":
        return (riga + 1, colonna)
    if direzione == "sinistra":
        return (riga, colonna - 1)
    if direzione == "destra":
        return (riga, colonna + 1)
    return (riga, colonna)


def subisci_danno(vita, danno):
    """Restituisce la vita dopo il danno, mai sotto zero."""
    return max(0, vita - danno)


def cura(vita, punti):
    """Restituisce la vita dopo la cura, mai sopra VITA_MASSIMA."""
    return min(VITA_MASSIMA, vita + punti)


def crea_stato():
    """Prepara lo stato iniziale del prototipo giocabile."""
    return {
        "mappa": [list(riga) for riga in MAPPA_BASE],
        "eroe": {"riga": 1, "colonna": 1, "vita": VITA_MASSIMA, "forza": 7, "pozioni": 1},
        "mostri": [
            {"nome": "Goblin", "riga": 1, "colonna": 6, "vita": 18, "attacco": 5},
            {"nome": "Ragno", "riga": 3, "colonna": 8, "vita": 14, "attacco": 4},
        ],
        "pozioni": {(3, 1), (4, 6)},
        "uscita": (1, 9),
        "messaggio": "Usa WASD o le frecce per muoverti, B per bere una pozione, Q per uscire.",
    }


def trova_mostro(mostri, riga, colonna):
    """Restituisce il dizionario del mostro vivo in (riga, colonna), oppure None."""
    for mostro in mostri:
        if mostro["vita"] > 0 and (mostro["riga"], mostro["colonna"]) == (riga, colonna):
            return mostro
    return None


def passo_gioco(stato, direzione):
    """Applica un passo di movimento/scontro allo stato e restituisce 'continua', 'vinto' o 'perso'."""
    eroe = stato["eroe"]
    mappa = stato["mappa"]
    nr, nc = prossima_casella(eroe["riga"], eroe["colonna"], direzione)

    if mappa[nr][nc] == "#":
        stato["messaggio"] = "C'è un muro!"
        return "continua"

    mostro = trova_mostro(stato["mostri"], nr, nc)
    if mostro is not None:
        mostro["vita"] = subisci_danno(mostro["vita"], eroe["forza"])
        if mostro["vita"] == 0:
            stato["messaggio"] = f"Hai sconfitto {mostro['nome']}!"
        else:
            eroe["vita"] = subisci_danno(eroe["vita"], mostro["attacco"])
            stato["messaggio"] = (
                f"Colpisci {mostro['nome']} (vita {mostro['vita']}), "
                f"ma ti ferisce (-{mostro['attacco']} HP)."
            )
            if eroe["vita"] == 0:
                return "perso"
        return "continua"

    eroe["riga"], eroe["colonna"] = nr, nc
    if (nr, nc) in stato["pozioni"]:
        stato["pozioni"].remove((nr, nc))
        eroe["pozioni"] += 1
        stato["messaggio"] = "Hai raccolto una pozione!"
    elif (nr, nc) == stato["uscita"]:
        stato["messaggio"] = "Hai raggiunto l'uscita: vittoria!"
        return "vinto"
    else:
        stato["messaggio"] = "Passo sicuro."
    return "continua"


def usa_pozione(stato):
    """Consuma una pozione dallo zaino per curare l'eroe."""
    eroe = stato["eroe"]
    if eroe["pozioni"] <= 0:
        stato["messaggio"] = "Non hai più pozioni."
        return
    eroe["pozioni"] -= 1
    eroe["vita"] = cura(eroe["vita"], 30)
    stato["messaggio"] = f"Bevi una pozione! Vita: {eroe['vita']}"


def main():
    from blessed import Terminal

    term = Terminal()
    stato = crea_stato()
    direzioni = {
        "w": "su",
        "s": "giu",
        "a": "sinistra",
        "d": "destra",
        "KEY_UP": "su",
        "KEY_DOWN": "giu",
        "KEY_LEFT": "sinistra",
        "KEY_RIGHT": "destra",
    }

    with term.cbreak(), term.hidden_cursor():
        esito = "continua"
        while esito == "continua":
            print(term.home + term.clear, end="")
            mappa = stato["mappa"]
            eroe = stato["eroe"]
            for r, riga in enumerate(mappa):
                for c, cella in enumerate(riga):
                    if (r, c) == (eroe["riga"], eroe["colonna"]):
                        simbolo = term.bold_green("@")
                    elif trova_mostro(stato["mostri"], r, c) is not None:
                        simbolo = term.bold_red("G")
                    elif (r, c) in stato["pozioni"]:
                        simbolo = term.cyan("P")
                    elif (r, c) == stato["uscita"]:
                        simbolo = term.bold_yellow(">")
                    elif cella == "#":
                        simbolo = term.bright_black("#")
                    else:
                        simbolo = "."
                    print(term.move_xy(c, r) + simbolo, end="")

            y = len(mappa) + 1
            print(
                term.move_xy(0, y)
                + f"Vita: {eroe['vita']}/{VITA_MASSIMA}  Pozioni: {eroe['pozioni']}"
            )
            print(term.move_xy(0, y + 1) + stato["messaggio"])
            print(term.move_xy(0, y + 2) + "Comandi: WASD/Frecce = muovi | B = bevi | Q = esci")

            tasto = term.inkey()
            chiave = tasto.name if tasto.is_sequence else tasto.lower()
            if chiave == "q":
                break
            if chiave == "b":
                usa_pozione(stato)
            elif chiave in direzioni:
                esito = passo_gioco(stato, direzioni[chiave])

        print(term.move_xy(0, len(stato["mappa"]) + 4) + f"Fine partita: {stato['messaggio']}")


if __name__ == "__main__":
    main()
