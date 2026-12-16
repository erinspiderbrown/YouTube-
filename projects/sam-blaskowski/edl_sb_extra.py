"""Soundbites added once the WTMJ / CITIUS Poland / Gatlin transcripts were in (16 Dec 2026).
citius_poland was filmed in front of a Diamond League / World Athletics logo wall: audio only (vsrc) with the quote on screen."""
EXTRA = [
    # 3d -> 4a: Wisconsin radio couldn't get enough of him
    ("^", "4a", "wtmj_news", 14.30, 21.50, dict(raw=1, name=("WTMJ 620", "Wisconsin's Midday News", ""))),
    # 4a -> 4b: Sam on running for Poland (audio over his own Instagram photos)
    ("^", "4b", "citius_poland", 31.40, 37.95, dict(raw=1, subs=0, vsrc="wtmj_news", vss=50.0,
                                                    quote="I want to inspire the next generation in Poland.", who="Sam Blaskowski · Poland, 2026")),
    # 7a -> 7b: Gatlin
    ("^", "7b", "gatlin_short", 7.20, 38.40, dict(raw=1, subfix=[("our sport", "our sport")],
                                                  name=("Justin Gatlin", "Olympic 100m champion, 2004", "Track Buzz"))),
]
