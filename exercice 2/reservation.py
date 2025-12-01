import uuid
from datetime import datetime

#classes d'exceptions

class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)

class CapaciteDepasseeException(ReservationException):
    pass

class NombreInvalideException(ReservationException):
    pass

class NomClientInvalideException(ReservationException):
    pass

#fonction de logging

def logger(message):
    """Ecrit toutes les operations (succes ou erreurs) dans un fichier log."""
    with open("reservations_log.txt", "a") as f:
        f.write(f"[{datetime.now()}] {message}\n")


#class evenement

class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.file_attente = []   # file d'attente si l'evenement est plein
        self.reservations = {}   # id_client -> info reservation

    def reserver(self, nom_client, nb_places):
        try:
            # Validation du nom
            if not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")

            # Validation du nombre
            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")

            # Capacite depassee -> file d'attente
            if self.places_reservees + nb_places > self.capacite:
                self.file_attente.append((nom_client, nb_places))
                msg = f"Evenement complet -> {nom_client} mis en file d'attente ({nb_places} places)."
                print(msg)
                logger(msg)
                return

            # OK -> reservation
            self.places_reservees += nb_places
            id_client = str(uuid.uuid4())  # identifiant unique

            self.reservations[id_client] = {
                "client": nom_client,
                "places": nb_places
            }

            msg = f"Reservation confirmee pour {nom_client} ({nb_places} places). ID = {id_client}"
            print(msg)
            logger(msg)

        except ReservationException as e:
            logger(f"ECHEC reservation : {nom_client} ({nb_places} places) -> {e}")
            raise e

    def afficher(self):
        print(f"Evenement: {self.nom} — {self.places_reservees}/{self.capacite} places reservees")
        print(f"File d'attente: {self.file_attente}")


#exemple d'utilisation
try:
    event = Evenement("Concert", 5)
    event.reserver("", 2)
except ReservationException as e:
    print("Erreur:", e)