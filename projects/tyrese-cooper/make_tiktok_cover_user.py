"""TikTok cover from the user's own Cooper thumbnail ("HE HAD IT ALL"), single mode: runner bottom, title on top."""
import sys; sys.path.insert(0, "/home/user/YouTube-/tools")
import thumb_to_tiktok_cover as T
WHITE = (255, 255, 255, 255)
T.single("/home/user/YouTube-/projects/tyrese-cooper/thumbnail_user.jpg", (0, 0, 1030, 1080), None,
         [([("HE HAD", WHITE)], 230, 130), ([("IT ALL", WHITE)], 230, 380)], sys.argv[1])
