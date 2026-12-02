import cv2, numpy as np
cap=cv2.VideoCapture("LAST_SHOT_owner_raw_1080.mp4"); frames=[]
while True:
    ok,f=cap.read()
    if not ok: break
    frames.append(f)
def tmpl(s):
    y,x=np.mgrid[-s:s+1,-s:s+1]/float(s)
    m=(np.abs(x)**0.6+np.abs(y)**0.6<=1).astype(np.float32)
    return m
def detect(f,thr=0.55):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg=cv2.medianBlur(g.astype(np.uint8),51).astype(np.float32)
    r=g-bg  # sparkle = positive uniform patch on dark
    out=[]
    for s in (18,24,30,36,42):
        t=tmpl(s); t=(t-t.mean())
        res=cv2.matchTemplate(r,t,cv2.TM_CCORR_NORMED)
        # normalized cross corr against mean-removed template
        ys,xs=np.where(res>thr)
        for y,x in zip(ys,xs): out.append((float(res[y,x]),x+s,y+s,s))
    out.sort(reverse=True); keep=[]
    for sc,x,y,s in out:
        if all((x-k[1])**2+(y-k[2])**2>(0.8*max(s,k[3]))**2 for k in keep): keep.append((sc,x,y,s))
    return keep[:3]
if __name__=="__main__":
    for n in (0,10,20,40,60,80,100,120,140,160,180,189):
        print(n,[(round(a,2),b,c,d) for a,b,c,d in detect(frames[n])])
