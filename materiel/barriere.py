"""Classe pour gerer la barriere (servo via PCA9685)."""

from adafruit_servokit import ServoKit


class Barriere:
    """Controle un servo-moteur via le PCA9685 (I2C)."""

    def __init__(self, canal=0, angle_ferme=0, angle_ouvert=90):
        self.kit = ServoKit(channels=16)
        self.canal = canal
        self.angle_ferme = angle_ferme
        self.angle_ouvert = angle_ouvert
        self.est_ouverte = False
        self.fermer()

    def ouvrir(self):
        """Positionne le servo a l'angle ouvert."""
        self.kit.servo[self.canal].angle = self.angle_ouvert
        self.est_ouverte = True

    def fermer(self):
        """Positionne le servo a l'angle ferme."""
        self.kit.servo[self.canal].angle = self.angle_ferme
        self.est_ouverte = False

   