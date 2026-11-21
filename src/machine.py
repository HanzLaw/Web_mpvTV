from player import mympv
from flaskr import webapp



class TVmachine:
    def __init__(self):
        webapp.app.run(debug=True, host="0.0.0.0")
        # self.start()
    def start(self):
        pass
        # tvplayer = mympv.Myplayer()
        # tvplayer.play("iphone6s_4k.mov")
        # tvplayer.wait()
