"""Regressioni della diagnostica; eseguire con python -m unittest test_assert_utils."""

import importlib.util
import io
import json
import random
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch

import assert_s1
import assert_s2
import assert_s3
import assert_s4
import assert_s5
from assert_utils import ErroreVerifica


class TestDiagnostica(unittest.TestCase):
    def test_risultato_errato_mostra_chiamata_valori_tipi_e_posizione(self):
        media = Mock(return_value=None)
        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s1.verifica("1.4", {"media": media})
        messaggio = str(catturato.exception)
        for dettaglio in (
            "Esercizio 1.4", "media(7, 3)", "Atteso: 5 (int)",
            "Ottenuto: None (NoneType)", "assert_s1.py, riga", "Suggerimento:",
        ):
            self.assertIn(dettaglio, messaggio)
        media.assert_called_once_with(7, 3)

    def test_eccezione_interna_mostra_funzione_riga_e_causa(self):
        def media(a, b):
            return a / 0

        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s1.verifica("1.4", {"media": media})
        messaggio = str(catturato.exception)
        for dettaglio in (
            "ZeroDivisionError", "Nella funzione media", "return a / 0",
            f"riga {media.__code__.co_firstlineno + 1}", "media(7, 3)",
        ):
            self.assertIn(dettaglio, messaggio)

    def test_risultato_errato_indica_anche_dove_e_definita_la_funzione(self):
        def media(a, b):
            return a + b

        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s1.verifica("1.4", {"media": media})
        messaggio = str(catturato.exception)
        self.assertIn("Funzione da controllare: media, definita in test_assert_utils.py", messaggio)
        self.assertIn(f"riga {media.__code__.co_firstlineno}", messaggio)
        self.assertIn("Ottenuto: 10 (int)", messaggio)

    def test_nomi_mancanti_in_tutti_i_moduli(self):
        for modulo, numero, nome in (
            (assert_s1, "1.4", "media"),
            (assert_s2, "2.1", "danno_subito"),
            (assert_s3, "3.4", "copia_con"),
            (assert_s4, "4.3", "conta_mostri"),
            (assert_s5, "5.3", "combatti"),
        ):
            with self.subTest(numero=numero):
                with self.assertRaises(ErroreVerifica) as catturato:
                    modulo.verifica(numero, {})
                self.assertIn(f"Nomi mancanti: {nome}", str(catturato.exception))
                self.assertIn("Esegui prima la cella", str(catturato.exception))

    def test_verifiche_corrette_mantengono_il_successo(self):
        def collauda(funzione):
            assert funzione(6) == 2

        casi = (
            (assert_s1, "1.4", {"media": lambda a, b: (a + b) / 2}),
            (assert_s2, "2.1", {
                "danno_subito": lambda colpo, armatura=2: max(0, colpo - armatura),
            }),
            (assert_s3, "3.4", {"copia_con": lambda zaino, oggetto: zaino + [oggetto]}),
            (assert_s4, "4.2", {
                "oro_di": lambda scheda: scheda.get("oro", 0),
                "ha_zaino": lambda scheda: "zaino" in scheda,
            }),
            (assert_s5, "5.2", {
                "collauda": collauda,
                "bonus_critico": lambda tiro: 2,
                "mutante_1": lambda tiro: 0,
                "mutante_2": lambda tiro: 0,
                "mutante_3": lambda tiro: 0,
            }),
        )
        for modulo, numero, namespace in casi:
            with self.subTest(numero=numero), redirect_stdout(io.StringIO()) as output:
                self.assertIsNone(modulo.verifica(numero, namespace))
                self.assertIn(f"✅ {numero} superato", output.getvalue())

    def test_identita_non_confusa_con_uguaglianza(self):
        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s4.verifica("4.2", {
                "oro_di": lambda scheda: scheda.get("oro", 0),
                "ha_zaino": lambda scheda: 1,
            })
        self.assertIn("True (bool)", str(catturato.exception))
        self.assertIn("Ottenuto: 1 (int)", str(catturato.exception))

        def aggiungi(oggetto, zaino=None):
            return (zaino or []) + [oggetto]

        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s2.verifica("2.8", {"aggiungi": aggiungi})
        self.assertIn("stesso oggetto", str(catturato.exception))
        self.assertIn("non una copia", str(catturato.exception))

    def test_effetti_collaterali_non_ripetuti(self):
        chiamate = []

        def aggiungi(oggetto, zaino=None):
            chiamate.append(oggetto)
            if zaino is None:
                zaino = []
            zaino.append(oggetto)
            return zaino

        with redirect_stdout(io.StringIO()):
            assert_s2.verifica("2.8", {"aggiungi": aggiungi})
        self.assertEqual(chiamate, ["spada", "pozione", "corda"])

    def test_dado_mantiene_controlli_casuali_e_mock(self):
        def tira_dado(facce=6):
            return random.randint(1, facce)

        def conta_valori(tira, valore, volte):
            return sum(tira() == valore for _ in range(volte))

        with redirect_stdout(io.StringIO()):
            assert_s2.verifica("2.6", {
                "tira_dado": tira_dado, "conta_valori": conta_valori,
            })
        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s2.verifica("2.6", {
                "tira_dado": lambda: 0, "conta_valori": conta_valori,
            })
        self.assertIn("Intervallo atteso (estremi inclusi): (1, 6)", str(catturato.exception))
        self.assertIn("Ottenuto: 0 (int)", str(catturato.exception))

    def test_mutanti_sopravvissuti_elencati(self):
        with self.assertRaises(ErroreVerifica) as catturato:
            assert_s5.verifica("5.2", {
                nome: (lambda *args: None) for nome in (
                    "bonus_critico", "collauda", "mutante_1", "mutante_2", "mutante_3",
                )
            })
        self.assertIn("Ottenuto: ['mutante_1', 'mutante_2', 'mutante_3']", str(catturato.exception))
        self.assertIn("collauda: mutanti non scoperti", str(catturato.exception))

    @unittest.skipUnless(importlib.util.find_spec("IPython"), "IPython non installato")
    def test_jupyter_mostra_solo_il_resoconto_senza_traceback_interno(self):
        from IPython.core.interactiveshell import InteractiveShell

        shell = InteractiveShell.instance()
        with patch.object(shell, "_showtraceback") as mostra:
            risultato = shell.run_cell(
                "from assert_s1 import verifica\n"
                "verifica('1.4', {'media': lambda a, b: None})"
            )
        self.assertIsInstance(risultato.error_in_exec, ErroreVerifica)
        mostra.assert_called_once()
        righe = mostra.call_args.args[2]
        self.assertEqual(len(righe), 1)
        self.assertIn("Atteso: 5 (int)", righe[0])
        self.assertNotIn("Traceback", righe[0])
        self.assertNotIn("assert_utils.py", righe[0])

    def test_tutte_le_celle_iniziali_ricevono_una_diagnosi(self):
        cartella = Path(__file__).parent
        for settimana in range(1, 6):
            quaderno, = cartella.glob(f"4CI nov-dic S{settimana} - *.ipynb")
            celle = json.loads(quaderno.read_text())["cells"]
            namespace = {}
            for indice, cella in enumerate(celle):
                if cella["cell_type"] != "code":
                    continue
                codice = "".join(cella["source"])
                with self.subTest(settimana=settimana, cella=indice):
                    with redirect_stdout(io.StringIO()):
                        if codice.startswith("# Verifica"):
                            with self.assertRaises(ErroreVerifica) as catturato:
                                exec(codice, namespace)
                            messaggio = str(catturato.exception)
                            self.assertIn("Esercizio", messaggio)
                            self.assertIn("riga", messaggio)
                            self.assertNotIn("almeno un controllo", messaggio)
                        else:
                            exec(compile(codice, f"<S{settimana}-cella-{indice}>", "exec"), namespace)


if __name__ == "__main__":
    unittest.main()
