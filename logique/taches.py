"""Threads pour la lecture des capteurs et le controle de la barriere."""

import threading
import time
import config
from materiel.capteur import CapteurUltrason
from materiel.barriere import Barriere
from logique.stationnement import Stationnement


def creer_composants():
    """Instancie capteurs, barriere et stationnement."""
    capteur_entree = CapteurUltrason(
        config.TRIG_ENTREE, config.ECHO_ENTREE, "entree"
    )
    capteur_sortie = CapteurUltrason(
        config.TRIG_SORTIE, config.ECHO_SORTIE, "sortie"
    )
    barriere = Barriere(
        config.SERVO_CANAL, config.ANGLE_FERME, config.ANGLE_OUVERT
    )
    stationnement = Stationnement(config.CAPACITE_MAX)
    return capteur_entree, capteur_sortie, barriere, stationnement


def tache_capteurs(capteur_entree, capteur_sortie, barriere, stationnement, stop_event):
    """Thread qui lit les capteurs et met a jour la machine a etats."""
    while not stop_event.is_set():
        entree = capteur_entree.detecter(config.DISTANCE_DETECTION_CM)
        sortie = capteur_sortie.detecter(config.DISTANCE_DETECTION_CM)

        action = stationnement.traiter_capteurs(entree, sortie)

        if action == "ouvrir":
            barriere.ouvrir()
        elif action == "fermer":
            time.sleep(config.DELAI_BARRIERE_OUVERTE)
            barriere.fermer()

        time.sleep(config.DELAI_LECTURE_CAPTEUR)


def lancer_threads(capteur_entree, capteur_sortie, barriere, stationnement):
    """Demarre le thread capteurs. Retourne (thread, stop_event)."""
    stop_event = threading.Event()
    t = threading.Thread(
        target=tache_capteurs,
        args=(capteur_entree, capteur_sortie, barriere, stationnement, stop_event),
        daemon=True,
    )
    t.start()
    return t, stop_event