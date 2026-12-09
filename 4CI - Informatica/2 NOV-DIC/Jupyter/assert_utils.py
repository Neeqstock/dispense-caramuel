"""Diagnostica condivisa delle verifiche, senza dipendenze esterne."""

import operator
import re
import traceback
from pathlib import Path
from types import CodeType


class ErroreVerifica(AssertionError):
    """Un fallimento che Jupyter mostra senza i frame interni del verificatore."""

    def __init__(self, messaggio, *, punto=""):
        super().__init__(messaggio)
        self.punto = punto

    def _render_traceback_(self):
        return [str(self)]


_CONFRONTI = {
    "==": operator.eq,
    "is": operator.is_,
    "is not": operator.is_not,
    "non contiene": lambda ottenuto, atteso: atteso not in ottenuto,
    "vero": lambda ottenuto, atteso: bool(ottenuto) == atteso,
    "intervallo": lambda ottenuto, atteso: atteso[0] <= ottenuto <= atteso[1],
}


def _valore(valore):
    return f"{valore!r} ({type(valore).__name__})"


def controlla(ottenuto, atteso, punto, suggerimento="", *, confronto="=="):
    """Valuta una sola volta il risultato, anche per funzioni con effetti collaterali."""
    if _CONFRONTI[confronto](ottenuto, atteso):
        return
    attesa = {
        "==": "Atteso",
        "is": "Atteso (stesso oggetto)",
        "is not": "Atteso (oggetto distinto da)",
        "non contiene": "Elemento che deve essere assente",
        "vero": "Valore di verità atteso",
        "intervallo": "Intervallo atteso (estremi inclusi)",
    }[confronto]
    messaggio = (
        f"Controllo: {punto}\n"
        f"{attesa}: {_valore(atteso)}\n"
        f"Ottenuto: {_valore(ottenuto)}"
    )
    if suggerimento:
        messaggio += f"\nSuggerimento: {suggerimento}"
    raise ErroreVerifica(messaggio, punto=punto)


def verifica(numero, namespace, test):
    """Mantiene il fallimento e riassume controllo, valori e posizione dell'errore."""
    if numero not in test:
        raise ValueError(f"Esercizio sconosciuto: {numero!r}. Disponibili: {', '.join(test)}")
    controllo, nomi = test[numero]
    intestazione = f"❌ Esercizio {numero} — {', '.join(nomi)}"
    mancanti = [nome for nome in nomi if nome not in namespace]
    if mancanti:
        raise ErroreVerifica(
            f"{intestazione}\n"
            f"Nomi mancanti: {', '.join(mancanti)}.\n"
            "Esegui prima la cella dell'esercizio."
        )
    try:
        controllo(*(namespace[nome] for nome in nomi))
    except Exception as errore:
        # Le eccezioni restano fallimenti: cambiamo solo la loro presentazione.
        frames = [
            frame for frame in traceback.extract_tb(errore.__traceback__)
            if frame.filename != __file__
        ]
        righe = [intestazione]
        if isinstance(errore, ErroreVerifica):
            righe.append(str(errore))
            identificatori = set(re.findall(r"\b\w+\b", errore.punto))
            for nome in nomi:
                codice = getattr(namespace[nome], "__code__", None)
                if nome in identificatori and isinstance(codice, CodeType):
                    righe.append(
                        f"Funzione da controllare: {nome}, definita in "
                        f"{Path(codice.co_filename).name}, riga {codice.co_firstlineno}"
                    )
        else:
            righe.append(f"Errore: {type(errore).__name__}: {errore}")
        if frames:
            ultimo = frames[-1]
            funzione = (
                "Punto della verifica" if ultimo.name == controllo.__name__
                else f"Nella funzione {ultimo.name}"
            )
            righe.append(
                f"{funzione}: {Path(ultimo.filename).name}, riga {ultimo.lineno}"
            )
            if ultimo.line and not isinstance(errore, ErroreVerifica):
                righe.append(f"Istruzione: {ultimo.line}")
            chiamata = next(
                (frame for frame in frames if frame.name == controllo.__name__), None
            )
            if chiamata and chiamata is not ultimo and chiamata.line:
                righe.append(f"Durante la verifica: {chiamata.line}")
        righe.append("Correggi il codice e riesegui la cella dell'esercizio e la verifica.")
        raise ErroreVerifica("\n".join(righe)) from None
