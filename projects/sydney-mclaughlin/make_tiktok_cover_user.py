"""TikTok cover from the user's own Sydney thumbnail (tools/thumb_to_tiktok_cover.py single mode)."""
import sys; sys.path.insert(0, "/home/user/YouTube-/tools")
import thumb_to_tiktok_cover as T
WHITE, RED = (255, 255, 255, 255), (226, 18, 26, 255)
T.single("/home/user/YouTube-/projects/sydney-mclaughlin/thumbnail_user_full.png", (0, 0, 765, 941), 596,
         [([("IT GETS", WHITE)], 230, 170), ([("WORSE", RED)], 280, 420)], sys.argv[1])
