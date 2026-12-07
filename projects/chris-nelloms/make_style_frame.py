import sys; sys.path.insert(0, '.')
from PIL import Image, ImageDraw
import nlgfx as G
S = '/tmp/claude-0/s/851109951036/scratchpad/nelloms/sf/'
def src(n):
    im = Image.open(S + n).convert('RGB'); w, h = im.size; cw = int(h * 4 / 3)
    return im.crop(((w - cw) // 2, 0, (w + cw) // 2, h))
p1 = G.archive_frame(src('a.png')).convert('RGBA'); G.name_tag(p1, 'Chris Nelloms', 'Dunbar High School · Dayton, Ohio · 1990')
G.credit(ImageDraw.Draw(p1), 'ESPN · Keebler International, 1990')
p2 = G.chapter_card(G.archive_frame(src('b.png')), '20.47', 'Ohio state meet · June 2, 1990', 'Still the Ohio record. 36 years later.')
p3 = G.chapter_card(G.archive_frame(src('c.png')), '2039', 'Inmate A372261 · first parole hearing', '40 years to life.', color='red')
p4 = G.quote_card(G.archive_frame(src('d.png')), "It's a bitter pill to swallow when one of the chosen such as you falls so low.", 'Judge John W. Kessler · Feb 12, 1999', color=G.RED)
sheet = Image.new('RGB', (1920, 1080))
for i, p in enumerate([p1, p2, p3, p4]):
    sheet.paste(p.convert('RGB').resize((960, 540), Image.LANCZOS), ((i % 2) * 960, (i // 2) * 540))
    p.convert('RGB').save(S + f'p{i+1}.jpg', quality=92)
sheet.save('style_frame.jpg', quality=92)
