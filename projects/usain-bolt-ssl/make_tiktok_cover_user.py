"""TikTok cover from the user's own Bolt thumbnail ($27 bank balance), split mode: face on top, phone below."""
import sys; sys.path.insert(0, "/home/user/YouTube-/tools")
import thumb_to_tiktok_cover as T
WHITE, RED = (255, 255, 255, 255), (226, 18, 26, 255)
T.split("/home/user/YouTube-/projects/usain-bolt-ssl/thumbnail_user_full.png", (40, 0, 880, 760), (880, 250, 1620, 930), 1000,
        [([("HOW BOLT", WHITE)], 150, 830), ([("WENT", WHITE), ("BROKE", RED)], 150, 1000)], sys.argv[1], band=(940, 1180))
