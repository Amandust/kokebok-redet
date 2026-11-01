from flask import Flask, render_template

app = Flask(__name__)

oppskrifter = [
    {
        "tittel": "Pannekaker",
        "beskrivelse": "Enkle, tynne pannekaker.",
        "ingredienser": ["3 dl mel", "5 dl melk", "3 egg", "1 klype salt"],
        "fremgangsmate": "Visp alt sammen. Stek i panne. Server med syltetøy."
    },
    {
        "tittel": "Vafler",
        "beskrivelse": "Sprø vafler til helgen.",
        "ingredienser": ["3 dl mel", "3 dl melk", "2 egg", "100 g smør"],
        "fremgangsmate": "Rør sammen. Stek i vaffeljern."
    },
    {
        "tittel": "Tomatsuppe",
        "beskrivelse": "Rask hverdagssuppe.",
        "ingredienser": ["1 boks tomater", "5 dl buljong", "1 løk", "1 ss olje"],
        "fremgangsmate": "Fres løk. Ha i tomater og buljong. La koke 15 min."
    }
]

@app.route("/")
def hjem():
    return render_template("hjem.html", oppskrifter=oppskrifter)

@app.route("/oppskrift/<int:id>")
def vis_oppskrift(id):
    oppskrift = oppskrifter[id]
    return render_template("oppskrift.html", oppskrift=oppskrift)

if __name__ == "__main__":
    app.run(debug=True, port=5001)