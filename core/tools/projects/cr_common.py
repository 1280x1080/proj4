"""CORE Gaming (Fortnite Chapter 8, Dec 6 streams) -> same Speed Edit look as the Jynxzi edits.
Source = JasonTheWeen VOD 2951558522 (allowed 2:01:33-4:05:12), 1920x1080 -> 30 fps keyframed.
Split: Jason's facecam (right-middle on stream) on top, the game below. Chat (top-left), the sub goal (top-right)
and Silky/Adapt's small cams (left) are cropped out, so no overlays or logos."""
from jx_common import *
CR_CAM = (1500, 473, 1803, 742)
CR_GAME = (450, 120, 1410, 973)
def crsplit(game=CR_GAME, cam=CR_CAM): return jsplit(game=game, cam=cam)
