from flask import Flask, abort, render_template

import db

app = Flask(__name__)


@app.route("/")
def hjem():
    kobling = db.koble_til()
    # ORDER BY sorterer. DESC = synkende, så den nyeste kommer først.
    # Har to samme tidspunkt, vinner den med høyest id.
    oppskrifter = kobling.execute(
        "SELECT * FROM oppskrifter ORDER BY opprettet DESC, id DESC"
    ).fetchall()
    kobling.close()
    return render_template("hjem.html", oppskrifter=oppskrifter)


@app.route("/oppskrift/<int:id>")
def vis_oppskrift(id):
    kobling = db.koble_til()
    # WHERE = bare raden med denne id-en. Kommaet i (id,) må være med,
    # fordi SQLite vil ha en samling verdier, også når det bare er én.
    oppskrift = kobling.execute(
        "SELECT * FROM oppskrifter WHERE id = ?", (id,)
    ).fetchone()
    kobling.close()

    # None = ingen oppskrift har denne id-en. Da viser vi "404 Not Found".
    if oppskrift is None:
        abort(404)

    return render_template("oppskrift.html", oppskrift=oppskrift)


@app.route("/oppskrift/ny")
def ny_oppskrift():
    return render_template("ny_oppskrift.html")


if __name__ == "__main__":
    app.run(debug=True, port=5001)