
from flask import Flask, render_template
from player import mympv


print("im flaskapp")

app = Flask(__name__)

app.register_blueprint(mympv.mpvbp)

components = [
    "player.html"
]

@app.route("/")
def APPentrance():
    return render_template("base.html", components=components)
