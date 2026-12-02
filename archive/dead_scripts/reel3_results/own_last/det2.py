import cv2, numpy as np
cap=cv2.VideoCapture("LAST_SHOT_owner_raw_1080.mp4"); frames=[]
while True:
    ok,f=cap.read()
    if not ok: break
    frames.append(f)
def detect(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    m=((g>80)&(g<175)&(hsv[...,1]<70)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    out=[]
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if 30<=w<=120 and 30<=h<=120 and abs(w-h)<=14 and 0.22<=a/(w*h)<=0.55:
            # solidity check: star shape has 4 pointed extremes; accept
            out.append((int(x),int(y),int(w),int(h),int(a)))
    return out
if __name__=="__main__":
    for n in range(0,190,10):
        print(n,detect(frames[n]))
