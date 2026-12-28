import json, subprocess, sys, wave, numpy as np, os
R = json.load(open("render.json"))
CL = "/mnt/user-data/uploads/One Touch/_cortes_editados/clips/"
WV = "/mnt/user-data/uploads/One Touch/_cortes_editados/"
def origin(cid, cap, guess):
    a = subprocess.run(["ffmpeg","-v","error","-i",CL+cid+".mp4","-t","12","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32)
    w = wave.open(WV+cap+".wav"); sr=16000
    s0 = int((guess-3)*sr); w.setpos(max(s0,0)); y = np.frombuffer(w.readframes(int(18*sr)), np.int16).astype(np.float32)
    seg = x[sr*2:sr*8]
    best = max(range(0, len(y)-len(seg), 16), key=lambda i: float(np.dot(y[i:i+len(seg)], seg)))
    return (s0 + best)/sr - 2.0
for cid in sys.argv[1:]:
    r = R[cid]; guess = r["clip_guess"]
    o = origin(cid, r["cap"], guess); off = r["start"] - o; D = r["dur"]; T = D + 3.5
    d = f"out/{cid}"
    fc = (f"[0:v]scale=1350:760,crop=1080:760,setpts=PTS-STARTPTS[v];[1:v][v]overlay=0:470:eof_action=pass[b];"
          f"[b][2:v]overlay=enable='lt(t,{D})'[t];[t][3:v]overlay=eof_action=pass:enable='lt(t,{D})'[c];"
          f"[c][4:v]overlay=enable='gte(t,{D})',format=yuv420p[o]")
    cmd = ["ffmpeg","-v","error","-y","-ss",f"{off:.3f}","-t",f"{D}","-i",CL+cid+".mp4",
           "-f","lavfi","-i","color=c=0x1B1B17:s=1080x1920:r=30","-loop","1","-i",f"{d}/title.png",
           "-f","concat","-safe","0","-i",f"{d}/caps.txt","-loop","1","-i",f"{d}/end.png",
           "-filter_complex",fc,"-map","[o]","-map","0:a:0","-af","asetpts=PTS-STARTPTS,apad=pad_dur=3.5",
           "-t",f"{T}","-r","30","-c:v","libx264","-preset","veryfast","-crf","21","-c:a","aac","-b:a","160k","-movflags","+faststart",f"final/{cid}.mp4"]
    os.makedirs("final", exist_ok=True)
    print(cid, "origin", round(o,2), "offset", round(off,2), flush=True)
    subprocess.run(cmd, check=True); print(cid, "ok", flush=True)
