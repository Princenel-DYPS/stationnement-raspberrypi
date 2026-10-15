#"""Test simple du servo via le PCA9685."""
from materiel.barriere import Barriere
import time

barriere = Barriere(canal=0, angle_ferme=0, angle_ouvert=90)
print("Barriere fermee")
time.sleep(2)
barriere.ouvrir()
print("Barriere ouverte")
time.sleep(2)
barriere.fermer()
print("Barriere fermee")