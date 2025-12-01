from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def main():
    chemin = "articles.csv"
    
    try:
        articles = charger_csv(chemin)
        print("Articles charges avec succes :")
        for a in articles:
            print(a)
            
    except FichierIntrouvableException as e:
        print("Erreur: fichier introuvable.")
    
    except LigneInvalideException as e:
        print("Erreur: ligne invalide dans le CSV.")
    
    except PrixNegatifException as e:
        print("Erreur: prix negatif detecte.")
    
    except CsvException as e:
        print("Erreur CSV generale:", e)
    
    except Exception as e:
        print("Erreur inconnue:", e)

if __name__ == "__main__":
    main()
