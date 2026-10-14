"""Test unitaire pour verifier le capteur d'entree."""

import sys
import time
sys.path.insert(0, "/home/pi/stationnement-raspberrypi")

from materiel.capteur import CapteurUltrason
import config


def test_capteur_entree():
    """Lit 5 mesures du capteur d'entree."""
    print("Test du capteur d'entree...")
    capteur = CapteurUltrason(config.TRIG_ENTREE, config.ECHO_ENTREE, "entree")

    for i in range(5):
        dist = capteur.lire_distance()
        detecte = capteur.detecter(config.DISTANCE_DETECTION_CM)
        print(f"  Lecture {i+1}: {dist} cm | Detecte: {detecte}")
        time.sleep(0.5)

    print("Test termine.")


if __name__ == "__main__":
    import RPi.GPIO as GPIO
    try:
        test_capteur_entree()
    finally:
        GPIO.cleanup()