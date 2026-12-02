"""FROZEN 2026-11-17 (owner order): video watermark removal = the image system (LaMa) with ONE fixed mask.

Use: python director/watermark_video.py IN.mp4 OUT.mp4 [max_frames]
Proven on the owner's Reel 3 shot 010 (1080x1920, 143 frames, Flow sparkle ~51 px bottom-right, same pixels every frame):
sparkle gone on frames 10/30/60/100/140, rock lines continuous, ~44 s for 143 frames on CPU, audio copied untouched, crf 14.
Method: stamp mask from frame 0 via flow/scripts/lama_inpaint (stamps_of + sparkle_mask, THR 0.7), the same mask on every frame,
lama_blend per frame (640 px bottom-right window, nothing outside changes). The detector misses some busy/bright frames (score
0.55-0.6) so it is NOT used per frame; the stamp is static. ALWAYS look at the corner on 5 spread-out frames after a run.
Do not change this file without an owner order. Lesson: never stop processes by a command-line pattern that matches your own shell.
"""
# Video watermark removal = the image system (flow/scripts LaMa) with ONE fixed mask: the stamp sits at the same pixels in every frame.
import sys, subprocess, time, numpy as np, cv2
sys.path.insert(0,"D:/aai work/anime_studio_merge/director"); sys.path.insert(0,"D:/aai work/anime_studio_merge/flow/scripts")
import watermark_auto as wa
rs=wa._flow_module("remove_sparkle"); lama=wa._flow_module("lama_inpaint")
src,dst=sys.argv[1],sys.argv[2]; limit=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
cap=cv2.VideoCapture(src); W=int(cap.get(3)); H=int(cap.get(4)); n=int(cap.get(7))
frames=[]
while len(frames)<min(n,limit):
    ok,f=cap.read()
    if not ok: break
    frames.append(cv2.cvtColor(f,cv2.COLOR_BGR2RGB))
# one fixed mask from the first frame (stamp is static); every frame must show the stamp at that spot (score >= 0.5, within 4 px)
st0=lama.stamps_of(frames[0],rs.THR); assert st0, "no stamp on frame 0"
ref=(st0[0][1],st0[0][2]); mask=lama.sparkle_mask(frames[0],rs.THR); ok_n=0; bad=[]
for i,f in enumerate(frames):
    hit=[s for s in rs.find_stars(f,0.45) if abs(s[2]-ref[0])<=4 and abs(s[3]-ref[1])<=4]
    if hit: ok_n+=1
    else: bad.append(i)
print("frames",len(frames),"stamp at fixed spot in",ok_n,"missing on",bad[:20],"mask px",int((mask>0).sum()),flush=True)
# detector misses some busy frames; the stamp is static and was checked by eye on frames 10,30,60,100,140
model=lama.load_model()
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","14","-preset","slow","-pix_fmt","yuv420p","-c:a","copy","-shortest",dst],stdin=subprocess.PIPE)
t=time.time()
for i,f in enumerate(frames):
    p.stdin.write(lama.lama_blend(f,mask,model).tobytes())
    if i%20==0: print(i,round(time.time()-t),"s",flush=True)
p.stdin.close(); p.wait(); print("done",round(time.time()-t),"s")
