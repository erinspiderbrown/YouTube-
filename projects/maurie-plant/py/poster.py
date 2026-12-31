"""Clean push-in on the MAURIE PLANT MEET words of the 2023 poster (the site's headline sits on the rest of it)."""
import subprocess,cv2,numpy as np
im=cv2.imread("web/rt.png")[:2000]; k=2560/900
for name,(cx,cy,w0,w1) in {"rc_p_poster":(629,335.5,430,404),"rc_p_poster2":(630,325,453,430)}.items():
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",f"src/{name}.mp4"],stdin=subprocess.PIPE)
    for i in range(192):
        w=(w0+(w1-w0)*i/191)*k; s=1920/w
        A=np.float32([[s,0,960-cx*k*s],[0,s,540-cy*k*s]])
        p.stdin.write(cv2.warpAffine(im,A,(1920,1080),flags=cv2.INTER_CUBIC).tobytes())
    p.stdin.close(); p.wait()
