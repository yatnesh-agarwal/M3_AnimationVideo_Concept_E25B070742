#!/usr/bin/env python3
"""
Silent reference-inspired renderer for Linear Transformations.
This Pillow renderer is included so the supplied MP4 can be rebuilt without
Manim's native Cairo/Pango system libraries. The parallel Manim scene in
manim_scene.py is the editable Manim implementation.
"""
from PIL import Image, ImageDraw, ImageFont
import math, subprocess, os, sys

W,H,FPS,DURATION = 1920,1080,2,330
BG=(0,0,0); WHITE=(232,236,239); MUTED=(139,158,168)
GRID=(25,57,66); AXIS=(66,111,121); GOLD=(244,198,105)
CORAL=(244,137,119); MINT=(111,220,190); TEAL=(32,92,84)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(sz,b=False): return ImageFont.truetype(BOLD if b else SERIF,sz)
def text(d,xy,s,sz=30,color=WHITE,b=False): d.text(xy,s,font=font(sz,b),fill=color)
def lerp(a,b,t): return a+(b-a)*max(0,min(1,t))
def arrow(d,a,b,color,width=7):
    d.line([a,b],fill=color,width=width)
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); L=24
    p1=(b[0]-L*math.cos(ang-.45),b[1]-L*math.sin(ang-.45))
    p2=(b[0]-L*math.cos(ang+.45),b[1]-L*math.sin(ang+.45))
    d.polygon([b,p1,p2],fill=color)
def point(x,y): return (int(620+130*x),int(690-130*y))
def grid(d,skew=False):
    # Cartesian grid; the skewed version suggests a transformed oblique lattice.
    for i in range(-2,6):
        if not skew:
            x=620+130*i
            d.line((x,300,x,820),fill=GRID,width=2)
            y=690-130*i
            d.line((220,y,1150,y),fill=GRID,width=2)
        else:
            x=620+130*i
            d.line((x-190,300,x+150,820),fill=GRID,width=2)
            y=690-130*i
            d.line((220,y,1150,y),fill=GRID,width=2)
    d.line((220,690,1150,690),fill=AXIS,width=4)
    d.line((620,270,620,840),fill=AXIS,width=4)
    text(d,(1140,712),"x",25); text(d,(590,250),"y",25)
    for i in range(0,5):
        text(d,(620+130*i-7,705),str(i),22,MUTED)
    text(d,(590,705),"0",22)
def mascot(d,x,y):
    # Small friendly marker character used in the source animation.
    r=28
    d.ellipse((x-r,y-r,x+r,y+r),fill=(248,204,116),outline=(255,230,170),width=3)
    d.ellipse((x-15,y-8,x-4,y+7),fill=WHITE); d.ellipse((x+4,y-8,x+15,y+7),fill=WHITE)
    d.ellipse((x-11,y-4,x-7,y+3),fill=(20,30,35)); d.ellipse((x+8,y-4,x+12,y+3),fill=(20,30,35))
    d.arc((x-12,y-1,x+12,y+18),0,180,fill=(45,35,20),width=3)
    d.line((x-19,y+20,x-31,y+42),fill=GOLD,width=6); d.line((x+19,y+20,x+28,y+42),fill=GOLD,width=6)
def scene_at(t):
    scenes=[
      (0,36,"A map that changes"),
      (36,94,"The rules of the journey"),
      (94,134,"Two arrows tell the story"),
      (134,194,"Find Mira’s destination"),
      (194,258,"What changed—and what survived?"),
      (258,330,"The map is now yours")]
    for a,b,title in scenes:
        if a<=t<b: return a,b,title
    return scenes[-1]
def draw_frame(t):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    a,b,title=scene_at(t); u=(t-a)/(b-a)
    text(d,(170,95),title, sixty:=60)
    skew=t>=22 and t<258
    grid(d,skew)
    # scene-specific content
    if a==0:
        text(d,(1200,330),"Where does Mira go?",32,GOLD)
        text(d,(1200,390),"Start: (1, 2)",30)
        text(d,(1200,440),"Follow two arrows.",30)
        text(d,(1200,490),"Predict every point.",30)
        q=point(1+3*u,2+u)
        arrow(d,point(0,0),q,GOLD,7); mascot(d,*q)
        text(d,(170,945),"One rule can move an entire plane.",29)
    elif a==36:
        text(d,(1200,330),"Addition survives",32,GOLD)
        text(d,(1200,390),"T(u + v) = T(u) + T(v)",28)
        text(d,(1200,445),"T: input vectors",28)
        text(d,(1200,495),"→ transformed vectors",28)
        text(d,(1200,545),"A transformation",28)
        text(d,(170,945),"Both rules must hold for ALL vectors and real scale factors.",26)
        if t<66:
            arrow(d,point(0,0),point(1,0),CORAL,7); arrow(d,point(0,0),point(0,2),MINT,7)
        elif t<80:
            text(d,(1200,330),"Scaling survives",32,GOLD)
            text(d,(1200,390),"T(cv) = cT(v)",29)
            text(d,(1200,445),"c: any real number",27)
            arrow(d,point(0,0),point(2,1),MINT,7)
        else:
            text(d,(1200,330),"The origin is fixed",32,GOLD)
            text(d,(1200,390),"T(0) = 0",30)
            text(d,(1200,445),"Translation moves 0.",27)
            text(d,(1200,495),"So it is not linear.",27)
            mascot(d,*point(0,0))
    elif a==94:
        text(d,(1200,330),"Columns = destinations",31,GOLD)
        text(d,(1200,400),"A = [ 2   1 ]",32)
        text(d,(1200,455),"    [ 0   1 ]",32)
        arrow(d,point(0,0),point(1,0),CORAL,8)
        arrow(d,point(0,0),point(0,1),MINT,8)
        text(d,(638,650),"e₁",25,CORAL); text(d,(638,555),"e₂",25,MINT)
        text(d,(170,945),"T(x e₁ + y e₂) = x T(e₁) + y T(e₂)",29)
    elif a==134:
        text(d,(1200,330),"Keep the same recipe",31,GOLD)
        text(d,(1200,390),"v = e₁ + 2e₂",30)
        text(d,(1200,445),"T(v) = (2, 0) + 2(1, 1)",27)
        text(d,(1200,500),"       = (2, 0) + (2, 2)",27)
        text(d,(170,945),"One transformed east step + two transformed north steps.",27)
        # Input and transformed path build progressively.
        q=point(2*min(1,u*1.5),0)
        arrow(d,point(0,0),q,CORAL,8)
        if u>.32:
            end=point(2+2*min(1,(u-.32)*1.6),2*min(1,(u-.32)*1.6))
            arrow(d,point(2,0),end,MINT,8)
        if u>.65:
            end=point(4,2); arrow(d,point(0,0),end,GOLD,8); mascot(d,*end)
            text(d,(1200,570),"Arrive at (4, 2)",30,GOLD)
            text(d,(1200,630),"x′ = 2 × 1 + 1 × 2 = 4",25)
            text(d,(1200,680),"y′ = 0 × 1 + 1 × 2 = 2",25)
    elif a==194:
        text(d,(1200,330),"Lengths can change",31,GOLD)
        text(d,(1200,390),"|e₁|: 1 → 2",29)
        text(d,(1200,445),"|e₂|: 1 → √2",29)
        text(d,(1200,500),"Angles can change too.",28)
        # parallelogram area and determinant
        p0=point(0,0); p1=point(2,0); p2=point(3,1); p3=point(1,1)
        d.polygon([p0,p1,p2,p3],fill=TEAL)
        arrow(d,p0,p1,CORAL,8); arrow(d,p0,p3,MINT,8)
        text(d,(1200,600),"Area: 1 → 2",30,GOLD)
        text(d,(1200,655),"det(A) = 2 × 1 − 1 × 0",26)
        text(d,(1200,705),"= 2",27)
        text(d,(1200,755),"Positive: orientation kept",25)
        text(d,(170,945),"Absolute determinant scales area; its sign tracks orientation.",26)
    else:
        text(d,(1200,330),"Three ideas to keep",31,GOLD)
        text(d,(1200,400),"1. Preserve combinations",28)
        text(d,(1200,470),"2. Follow basis columns",28)
        text(d,(1200,540),"3. Read the determinant",28)
        q=point(4,2); arrow(d,point(0,0),q,GOLD,8); mascot(d,*q)
        text(d,(170,945),"A matrix is a rule for moving the whole space.",29)
        text(d,(170,1000),"SILENT EDITION  •  NO VOICE-OVER  •  1080p",20,MUTED)
    return im

def main(out="linear_transformations_silent.mp4"):
    cmd=["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
         "-an","-c:v","libx264","-preset","ultrafast","-crf","20","-pix_fmt","yuv420p",
         "-vf","fps=24,format=yuv420p","-movflags","+faststart",out]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    total=FPS*DURATION
    for i in range(total):
        proc.stdin.write(draw_frame(i/FPS).tobytes())
        if i%240==0: print(f"Rendered {i}/{total} frames",flush=True)
    proc.stdin.close()
    if proc.wait()!=0: raise RuntimeError("ffmpeg encoding failed")
if __name__=="__main__":
    main(sys.argv[1] if len(sys.argv)>1 else "linear_transformations_silent.mp4")
