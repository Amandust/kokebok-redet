from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hjem():
    oppskrift = {
        "tittel": "Pannekaker",
        "beskrivelse": "Enkle, tynne pannekaker.",
        "ingredienser": ["3 dl mel", "5 dl melk", "3 egg", "1 klype salt"],
        "fremgangsmate": "Visp alt sammen. Stek i panne. Server med syltetøy."
    }
    return render_template("oppskrift.html", oppskrift=oppskrift)

if __name__ == "__main__":
    app.run(debug=True, port=5001)