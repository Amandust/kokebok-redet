from flask import Flask

app = Flask(__name__)

@app.route("/")
def hjem():
    return "Hei! Velkommen til kokeboka 🪺"

if __name__ == "__main__":
    app.run(debug=True, port=5001)