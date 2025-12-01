#class exceptions 

class TransactionException(Exception):
    """Exception générale pour toutes les erreurs de transaction."""
    pass


class MontantNegatifException(TransactionException):
    """Le montant fourni est négatif ou nul."""
    def __init__(self, montant):
        super().__init__(f"Montant invalide : {montant}. Le montant doit etre positif.")


class SoldeInsuffisantException(TransactionException):
    """Solde insuffisant pour effectuer un retrait."""
    def __init__(self, solde, montant):
        super().__init__(f"Solde insuffisant ({solde}€) pour retirer {montant}€.")


#classe compte bancaire
class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    # Méthode interne pour logger erreurs
    def logger(self, message):
        with open("erreurs_log.txt", "a") as f:
            f.write(message + "\n")

    def deposer(self, montant):
        if montant <= 0:
            erreur = f"ERREUR dépôt negatif : {montant}€"
            self.logger(erreur)
            raise MontantNegatifException(montant)

        self.solde += montant

    def retirer(self, montant):
        if montant <= 0:
            erreur = f"ERREUR retrait negatif : {montant}€"
            self.logger(erreur)
            raise MontantNegatifException(montant)

        if montant > self.solde:
            erreur = f"ERREUR solde insuffisant : retrait {montant}€ avec solde {self.solde}€"
            self.logger(erreur)
            raise SoldeInsuffisantException(self.solde, montant)

        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


#exemple 
try:
    compte = CompteBancaire("Alice", 50)
    compte.deposer(-20)
except TransactionException as e:
    print("Erreur:", e)
