"""Point d'entree : lance le thread des capteurs et le serveur web Flask."""

from flask import Flask, render_template, jsonify, redirect, url_for
import RPi.GPIO as GPIO
import config
from logique.taches import creer_composants, lancer_threads

app = Flask(__name__)

capteur_entree, capteur_sortie, barriere, stationnement = creer_composants()


def lire_etat():
    """Construit le dictionnaire avec toutes les infos du stationnement."""
    compteur = stationnement.get_compteur()
    return {
        "etat": stationnement.get_etat(),
        "compteur": compteur,
        "capacite": config.CAPACITE_MAX,
        "places_libres": config.CAPACITE_MAX - compteur,
        "barriere_ouverte": barriere.est_ouverte,
    }


@app.route("/")
def index():
    """Page principale : affiche l'etat du stationnement."""
    return render_template("index.html", **lire_etat())


@app.route("/api/etat")
def api_etat():
    """Route API : retourne l'etat en JSON pour le rafraichissement JS."""
    return jsonify(lire_etat())


@app.route("/barriere/<action>", methods=["POST"])
def commander_barriere(action):
    """Ouvre ou ferme la barriere manuellement depuis le bouton web."""
    if action == "ouvrir":
        barriere.ouvrir()
    elif action == "fermer":
        barriere.fermer()
    return redirect(url_for("index"))


if __name__ == "__main__":
    thread, stop_event = lancer_threads(
        capteur_entree, capteur_sortie, barriere, stationnement
    )
    try:
        app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)
    finally:
        stop_event.set()
        thread.join(timeout=2)
        barriere.fermer()
        GPIO.cleanup()
        print("Systeme arrete.")