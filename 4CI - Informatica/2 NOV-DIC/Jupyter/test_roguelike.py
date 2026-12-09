"""Test della logica pura del roguelike S5 (eseguibile con python -m unittest)."""

import unittest

from roguelike_blessed import (
    VITA_MASSIMA,
    crea_stato,
    cura,
    passo_gioco,
    prossima_casella,
    subisci_danno,
    trova_mostro,
    usa_pozione,
)


class TestRoguelike(unittest.TestCase):
    def test_prossima_casella_direzioni(self):
        self.assertEqual(prossima_casella(2, 3, "su"), (1, 3))
        self.assertEqual(prossima_casella(2, 3, "giu"), (3, 3))
        self.assertEqual(prossima_casella(2, 3, "sinistra"), (2, 2))
        self.assertEqual(prossima_casella(2, 3, "destra"), (2, 4))

    def test_danno_e_cura_casi_limite(self):
        self.assertEqual(subisci_danno(10, 30), 0)
        self.assertEqual(subisci_danno(50, 0), 50)
        self.assertEqual(cura(90, 30), VITA_MASSIMA)
        self.assertEqual(cura(50, 0), 50)

    def test_muro_blocca_eroe(self):
        stato = crea_stato()
        esito = passo_gioco(stato, "su")
        self.assertEqual(esito, "continua")
        self.assertEqual((stato["eroe"]["riga"], stato["eroe"]["colonna"]), (1, 1))

    def test_movimento_scontro_e_pozione(self):
        stato = crea_stato()
        self.assertEqual(passo_gioco(stato, "destra"), "continua")
        self.assertEqual((stato["eroe"]["riga"], stato["eroe"]["colonna"]), (1, 2))
        stato["eroe"]["vita"] = 60
        usa_pozione(stato)
        self.assertEqual(stato["eroe"]["vita"], 90)
        self.assertEqual(stato["eroe"]["pozioni"], 0)
        self.assertIsNotNone(trova_mostro(stato["mostri"], 1, 6))


if __name__ == "__main__":
    unittest.main()
