

import threading

class Stationnement:

    def __init__(self, capacite_max=10):
        self.capacite_max = capacite_max
        self.compteur = 0
        self.etat = "IDLE"
        self.lock = threading.Lock()

    def get_compteur(self):
        with self.lock:
            return self.compteur

    def get_etat(self):
        with self.lock:
            return self.etat

    def est_plein(self):
        with self.lock:
            return self.compteur >= self.capacite_max

    def traiter_capteurs(self, entree_detecte, sortie_detecte):
        
        with self.lock:

            
            # ETAT : IDLE (au repos)
           
            if self.etat == "IDLE":

                # Capteur entree detecte + pas plein → voiture approche
                if entree_detecte and self.compteur < self.capacite_max:
                    self.etat = "APPROCHE_ENTREE"
                    return "ouvrir"

                # Capteur sortie detecte + au moins 1 voiture → voiture veut sortir
                elif sortie_detecte and self.compteur > 0:
                    self.etat = "APPROCHE_SORTIE"
                    return "ouvrir"

            # ETAT : APPROCHE_ENTREE
            # La voiture a ete detectee par le capteur d'entree.
            
            elif self.etat == "APPROCHE_ENTREE":

                
                if sortie_detecte:
                    self.etat = "CONFIRME_ENTREE"
                    # Pas encore de compteur+1, on attend qu'elle finisse de passer

                # Le capteur d'entree ne detecte PLUS et le capteur
                # de sortie n'a JAMAIS detecte → la voiture a RECULE.
                elif not entree_detecte and not sortie_detecte:
                    self.etat = "IDLE"
                    return "fermer"  # fermer sans compter

            
            #  CONFIRME_ENTREE
            
            elif self.etat == "CONFIRME_ENTREE":

                # Plus rien detecte par aucun capteur,la voiture
                # est completement passee.
                if not entree_detecte and not sortie_detecte:
                    self.compteur += 1
                    self.etat = "IDLE"
                    return "fermer"

            # APPROCHE_SORTIE 
            elif self.etat == "APPROCHE_SORTIE":

                # Capteur d'entree detecte aussi → passage confirme
                if entree_detecte:
                    self.etat = "CONFIRME_SORTIE"

                # Capteur sortie plus detecte et entree jamais detecte
           
                elif not sortie_detecte and not entree_detecte:
                    self.etat = "IDLE"
                    return "fermer"

           
            elif self.etat == "CONFIRME_SORTIE":

               
                if not entree_detecte and not sortie_detecte:
                    self.compteur -= 1
                    self.etat = "IDLE"
                    return "fermer"

            return None