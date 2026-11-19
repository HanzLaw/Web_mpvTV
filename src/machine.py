from player import mympv
from flaskr import webapp



class TVmachine:
    def __init__(self):
        # self.start()
        webapp.app.run(debug=True)
    def start(self):
        tvplayer = mympv.Myplayer()
        tvplayer.play("iphone6s_4k.mov")
        tvplayer.wait()
