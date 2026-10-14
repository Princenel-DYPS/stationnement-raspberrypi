"""Machine a etats du stationnement."""

import threading


class Stationnement:
    """Gere le compteur de voitures et la machine a etats."""

    ETATS = [
        "IDLE",
        "DANS_BARRIERE_ENTREE",
        "VOITURE_DANS_STATIONNEMENT",
        "DANS_BARRIERE_SORTIE",
        "VOITURE_HORS_STATIONNEMENT",
    ]

    def __init__(self, capacite_max=10):
        self.capacite_max = capacite_max
        self.compteur = 0
        self.etat = "IDLE"
        self.lock = threading.Lock()

    def get_compteur(self):
        """Retourne le nombre de voitures (thread-safe)."""
        with self.lock:
            return self.compteur

    def get_etat(self):
        """Retourne l'etat courant (thread-safe)."""
        with self.lock:
            return self.etat

    def est_plein(self):
        """Retourne True si le stationnement est plein."""
        with self.lock:
            return self.compteur >= self.capacite_max

    def traiter_capteurs(self, entree_detecte, sortie_detecte):
        """Met a jour l'etat selon les capteurs.

        Retourne l'action a faire: 'ouvrir', 'fermer', ou None.
        """
        with self.lock:
            action = None

            if self.etat == "IDLE":
                if entree_detecte and self.compteur < self.capacite_max:
                    self.etat = "DANS_BARRIERE_ENTREE"
                    action = "ouvrir"
                elif sortie_detecte and self.compteur > 0:
                    self.etat = "DANS_BARRIERE_SORTIE"
                    action = "ouvrir"

            elif self.etat == "DANS_BARRIERE_ENTREE":
                if not entree_detecte:
                    self.etat = "VOITURE_DANS_STATIONNEMENT"
                    self.compteur += 1
                    action = "fermer"

            elif self.etat == "VOITURE_DANS_STATIONNEMENT":
                if not entree_detecte and not sortie_detecte:
                    self.etat = "IDLE"

            elif self.etat == "DANS_BARRIERE_SORTIE":
                if not sortie_detecte:
                    self.etat = "VOITURE_HORS_STATIONNEMENT"
                    self.compteur -= 1
                    action = "fermer"

            elif self.etat == "VOITURE_HORS_STATIONNEMENT":
                if not entree_detecte and not sortie_detecte:
                    self.etat = "IDLE"

            return action