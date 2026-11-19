
from flask import Flask, render_template


print("im flaskapp")

app = Flask(__name__)

from player import mympv
app.register_blueprint(mympv.mpvbp)

components = [
    "player.html"
]

@app.route("/")
def APPentrance():
    return render_template("base.html", components=components)
