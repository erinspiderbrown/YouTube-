"""TikTok cover from the user's own Zhoya thumbnail ("THIS IS BAD!"), single mode: Sasha bottom, title on top."""
import sys; sys.path.insert(0, "/home/user/YouTube-/tools")
import thumb_to_tiktok_cover as T
WHITE = (255, 255, 255, 255); RED = (232, 20, 24, 255)
T.single("/home/user/YouTube-/projects/sasha-zhoya/thumbnail_user.jpg", (0, 0, 690, 720), None,
         [([("THIS IS", WHITE)], 240, 220), ([("BAD!", RED)], 320, 470)], sys.argv[1])
