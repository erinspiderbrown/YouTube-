from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
im=Image.open('fr/c_1.5.png').convert('RGB'); a=np.asarray(im).astype(np.float32)
g=np.clip((np.arange(1920)-1050)/420,0,1)**1.1*.90
a=a*(1-g[:,None,None])+np.array([22,6,40])*g[:,None,None]
im=Image.fromarray(a.astype(np.uint8)); F='/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf'
sh=Image.new('L',im.size,0); L=[("HE'S NOT",1395,150),("EVEN TRYING?",1540,118)]
for t,y,s in L: ImageDraw.Draw(sh).text((540,y+8),t,font=ImageFont.truetype(F,s),fill=230,anchor='mt')
im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(14)))
for t,y,s in L: ImageDraw.Draw(im).text((540,y),t,font=ImageFont.truetype(F,s),fill='white',anchor='mt')
im.save('/home/user/YouTube-/projects/bronson-hearn-smith/tiktok_cover.jpg',quality=95); im.resize((540,960)).save('fr/cv.jpg')
