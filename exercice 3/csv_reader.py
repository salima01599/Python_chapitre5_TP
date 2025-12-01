import os
import csv

# Exceptions metier

class CsvException(Exception):
    pass

class FichierIntrouvableException(CsvException):
    pass

class LigneInvalideException(CsvException):
    pass

class PrixNegatifException(CsvException):
    pass


# Fonction pour charger CSV

def charger_csv(chemin):
    """Lit un fichier CSV et renvoie une liste de dictionnaires.
    Chaque dictionnaire: {'id':..., 'nom':..., 'prix':...}"""
    
    if not os.path.exists(chemin):
        raise FichierIntrouvableException(f"Le fichier {chemin} est introuvable.")
    
    articles = []
    
    with open(chemin, newline='', encoding='utf-8') as f:
        reader = csv.reader(f, delimiter=';')
        for i, ligne in enumerate(reader, start=1):
            if not ligne or all(cell.strip() == "" for cell in ligne):
                continue  # ignorer lignes vides
            
            if len(ligne) != 3:
                raise LigneInvalideException(f"Ligne {i} invalide: {ligne}")
            
            id_article, nom, prix_str = ligne
            
            try:
                prix = float(prix_str)
            except ValueError:
                raise LigneInvalideException(f"Ligne {i}: prix non numerique -> {prix_str}")
            
            if prix < 0:
                raise PrixNegatifException(f"Ligne {i}: prix negatif -> {prix}")
            
            articles.append({
                "id": id_article.strip(),
                "nom": nom.strip(),
                "prix": prix
            })
    
    return articles
