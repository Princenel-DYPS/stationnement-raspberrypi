"""Classe pour gerer un capteur ultrasonique HC-SR04."""

import RPi.GPIO as GPIO
import time


class CapteurUltrason:
    #Represente un capteur HC-SR04 branche sur deux pins GPIO.

    def __init__(self, pin_trig, pin_echo, nom="capteur"):
        self.pin_trig = pin_trig
        self.pin_echo = pin_echo
        self.nom = nom

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin_trig, GPIO.OUT)
        GPIO.setup(self.pin_echo, GPIO.IN)
        GPIO.output(self.pin_trig, False)
        time.sleep(0.1)

    def lire_distance(self):
        """Envoie une impulsion et mesure la distance en cm.
        Retourne la distance ou -1 si timeout.
        """
        GPIO.output(self.pin_trig, True)
        time.sleep(0.00001)
        GPIO.output(self.pin_trig, False)

        timeout = time.time() + 0.04

        debut = time.time()
        while GPIO.input(self.pin_echo) == 0:
            debut = time.time()
            if debut > timeout:
                return -1

        fin = time.time()
        while GPIO.input(self.pin_echo) == 1:
            fin = time.time()
            if fin > timeout:
                return -1

        duree = fin - debut
        distance = (duree * 34300) / 2
        return round(distance, 2)

    def detecter(self, seuil_cm):
        #Retourne True si un objet est a moins de seuil_cm
        dist = self.lire_distance()
        if dist == -1:
            return False
        return dist < seuil_cm