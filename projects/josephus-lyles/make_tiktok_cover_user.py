"""TikTok cover from the user's own Josephus thumbnail ("WHAT REALLY HAPPENED"), single mode: Josephus bottom, title on top."""
import sys; sys.path.insert(0, "/home/user/YouTube-/tools")
import thumb_to_tiktok_cover as T
WHITE = (255, 255, 255, 255); RED = (232, 20, 24, 255)
T.single("/home/user/YouTube-/projects/josephus-lyles/thumbnail_user.jpg", (60, 0, 930, 941), None,
         [([("WHAT REALLY", WHITE)], 175, 250), ([("HAPPENED", RED)], 230, 450)], sys.argv[1])
