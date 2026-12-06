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

class Myplayer:
    def __init__(self):
        self.player = mpv.MPV(
            vo="gpu",
            gpu_context="wayland",
            hwdec="auto",
            log_handler=print,
            loglevel="warn",
            ytdl=True,
        )


    def play(self, filename:str):
        path = SAMPLES_DIR / filename
        self.player.play(str(path))

    def stop(self):
        self.player.stop()

    def wait(self):
        self.player.wait_for_playback()

    def is_alive(self) -> bool:
        if self.player.core_shutdown or self.player._event_thread is None:
            return False
        return True


tvplr = Myplayer()
# if tvplr.is_alive(): print("mpvalive")
print("thisismympv")
mpvbp = Blueprint('mpvbp', __name__, template_folder='templates')

# @mpvbp.route('/playbtn', methods=['POST'])
# def plaympv():
#     tvplr = Myplayer()
#     tvplr.play("iphone6s_4k.mov")
#     tvplr.wait()
#     return '', 204



@mpvbp.route('/<playbackaction>', methods=['POST'])
def actionmpv(playbackaction):
    match playbackaction:
        case "playbtn":
            tvplr.play("iphone6s_4k.mov")
        case "stopbtn":
            tvplr.stop()
    tvplr.wait()
    return '', 204
