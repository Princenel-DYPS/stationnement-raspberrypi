"""Point d'entree du systeme de stationnement."""

import signal
import sys
import RPi.GPIO as GPIO
from logique.taches import creer_composants, lancer_threads


def main():
    """Demarre le systeme de stationnement."""
    print("Demarrage du systeme de stationnement...")

    capteur_entree, capteur_sortie, barriere, stationnement = creer_composants()
    thread, stop_event = lancer_threads(
        capteur_entree, capteur_sortie, barriere, stationnement
    )

    def arreter(sig, frame):
        print("\nArret du systeme...")
        stop_event.set()
        thread.join(timeout=2)
        barriere.fermer()
        GPIO.cleanup()
        print("Systeme arrete.")
        sys.exit(0)

    signal.signal(signal.SIGINT, arreter)

    print("Systeme actif. Ctrl+C pour arreter.")
    while True:
        etat = stationnement.get_etat()
        compte = stationnement.get_compteur()
        print(f"\rEtat: {etat} | Voitures: {compte}", end="", flush=True)
        import time
        time.sleep(1)


if __name__ == "__main__":
    main()