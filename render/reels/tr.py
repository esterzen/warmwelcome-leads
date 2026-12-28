import json,sys,wave,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
out={}
for v in ['v50','v59','v44']:
    w_=wave.open(f'/mnt/user-data/uploads/One Touch/_reels_dez/{v}.wav'); a=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='pt',word_timestamps=True,vad_filter=True)
    words=[]
    for s in segs:
        for w in s.words: words.append([round(w.start,2),round(w.end,2),w.word.strip()])
    out[v]=words
    print(v,len(words),flush=True)
json.dump(out,open('words.json','w'),ensure_ascii=False)
