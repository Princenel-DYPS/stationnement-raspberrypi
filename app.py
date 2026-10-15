from flask import Flask, render_template, jsonify, request, redirect, url_for
import RPi.GPIO as GPIO
import config
from logique.taches import creer_composants, lancer_threads

app = Flask(__name__)

capteur_e, capteur_s, barriere, stat = creer_composants()
thread, stop_event = lancer_threads(capteur_e, capteur_s, barriere, stat)


@app.route("/")
def index():
    return render_template(
        "index.html",
        compteur=stat.get_compteur(),
        capacite=config.CAPACITE_MAX,
        est_plein=stat.est_plein(),
        barriere_ouverte=barriere.est_ouverte,
        places_libres=config.CAPACITE_MAX - stat.get_compteur(),
        etat=stat.get_etat()
    )


@app.route("/api/etat")
def api_etat():
    return jsonify({
        "compteur": stat.get_compteur(),
        "capacite": config.CAPACITE_MAX,
        "est_plein": stat.est_plein(),
        "barriere_ouverte": barriere.est_ouverte,
        "etat": stat.get_etat(),
        "places_libres": config.CAPACITE_MAX - stat.get_compteur()
    })


@app.route("/barriere/<action>", methods=["POST"])
def controle_barriere(action):
    etat_actuel = stat.get_etat()

    if etat_actuel != "IDLE":
        return redirect(url_for("index"))

    if action == "ouvrir":
        barriere.ouvrir()
    elif action == "fermer":
        barriere.fermer()

    return redirect(url_for("index"))


if __name__ == "__main__":
    try:
        app.run(
            host="0.0.0.0",
            port=5000,
            debug=False,
            use_reloader=False
        )
    finally:
        stop_event.set()
        thread.join(timeout=2)
        GPIO.cleanup()