import unittest
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)

class TestCsv(unittest.TestCase):

    def test_csv_valide(self):
        articles = charger_csv("tests/articles_valides.csv")
        self.assertEqual(len(articles), 3)
        self.assertIn("id", articles[0])
        self.assertIn("nom", articles[0])
        self.assertIn("prix", articles[0])

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("tests/fichier_inexistant.csv")

    def test_prix_texte(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv("tests/prix_texte.csv")

    def test_prix_negatif(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv("tests/prix_negatif.csv")

if __name__ == "__main__":
    unittest.main()
