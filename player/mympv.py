from config import SAMPLES_DIR
import mpv
from flask import Blueprint, render_template

# player = mpv.MPV(
#     vo="gpu",
#     gpu_context="wayland",
#     hwdec="auto",
#     log_handler=print,
#     loglevel="warn",
# )
#
# def play(filename:str):
#     path = SAMPLES_DIR / filename
#     player.play(str(path))
#
# def wait():
#     player.wait_for_playback()

print("thisismympv")
mpvbp = Blueprint('mpvbp', __name__, template_folder='templates')


class Myplayer:
    def __init__(self):
        self.player = mpv.MPV(
            vo="gpu",
            gpu_context="wayland",
            hwdec="auto",
            log_handler=print,
            loglevel="warn",
        )


    def play(self, filename:str):
        path = SAMPLES_DIR / filename
        self.player.play(str(path))

    def wait(self):
        self.player.wait_for_playback()
