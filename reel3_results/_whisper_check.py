import sys,wave,struct,math
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
out=[]
for u in ("007","008A","008B","009"):
    segs,info=m.transcribe(f"a_{u}.wav",vad_filter=False,beam_size=1)
    out.append(f"CLIP {u} lang {info.language} {info.language_probability:.2f}")
    for s in segs: out.append(f"   {s.start:.1f}-{s.end:.1f} {ascii(s.text[:70])} nsp {s.no_speech_prob:.2f}")
for u in ("011","014","015A","016A"):
    p=f"D:/aai work/anime_studio_merge/voice_system/unit_audio/en/{u}.wav"
    w=wave.open(p);n=w.getnframes();sr=w.getframerate();ch=w.getnchannels();d=struct.unpack('<%dh'%(n*ch),w.readframes(n))
    wins=[]
    for k in range(int(n/sr/0.25)+1):
        s=d[int(k*0.25*sr)*ch:int((k+1)*0.25*sr)*ch]
        if s:
            r=math.sqrt(sum(x*x for x in s)/len(s))/32768
            wins.append((k*0.25,20*math.log10(r+1e-9)))
    act=[t for t,l in wins if l>-45]
    out.append(f"WAV {u} dur {n/sr:.2f}s speech windows (> -45 dB): {act[0] if act else None} to {act[-1]+0.25 if act else None}")
    segs,info=m.transcribe(p,vad_filter=False,beam_size=1)
    for s in segs: out.append(f"   whisper {s.start:.1f}-{s.end:.1f} {ascii(s.text[:90])}")
open("_whisper_report.txt","w").write("\n".join(out))
