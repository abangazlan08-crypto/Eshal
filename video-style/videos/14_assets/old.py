import json,urllib.request,urllib.error,base64,subprocess,concurrent.futures as cf
T={'osman':"Eh, dah makan ke belum? Duduklah dulu, hujan lebat lagi kat luar tu. ... Dua puluh lima tahun, gambar ni saja yang saya tengok. ... Abang jual semua ni. Haji boleh tunggu. Nab tak boleh.",
'zainab':"Eh, abang dah balik? Nab ada simpan kuih sikit untuk abang tu. ... Telekung ni Nab simpan untuk ke sana. ... Bang... kita dah tak payah tengok gambar."}
D={'osman':"A Malaysian Malay man in his early sixties from Kuala Lumpur, native Bahasa Melayu speaker with a natural Malaysian accent, not Indonesian. Low-pitched, slightly hoarse and gravelly aged voice, tired but kind, slow, humble and warm. Perfect audio quality.",
'zainab':"A Malaysian Malay woman in her early sixties, a village grandmother from Malaysia, native Bahasa Melayu speaker with a natural Malaysian accent, not Indonesian. Low-pitched, soft, slightly husky aged voice, slow, gentle, motherly and patient. Perfect audio quality."}
def post(u,b):return urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/'+u,json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=200).read()
def design(w):
    try:
        d=json.loads(post('text-to-voice/design',{'voice_description':D[w],'model_id':'eleven_ttv_v3','text':T[w],'guidance_scale':5}));o=[]
        for i,p in enumerate(d['previews']):open(f'vt/{w}_d{i+1}.mp3','wb').write(base64.b64decode(p['audio_base_64']));o.append((i+1,p['generated_voice_id']))
        json.dump(o,open(f'vt/{w}_design.json','w'));return w,o
    except urllib.error.HTTPError as e:return w,e.code,e.read()[:300]
TAG={'osman':'[elderly man] [hoarse] [low voice] [slowly] ','zainab':'[elderly woman] [low voice] [softly] [slowly] '}
C={'osman':[('zain','SrWU271vZiNf2mrBhzL5',.9),('hasnan','C1gMsiiE7sXAt59fmvYg',.88),('imran','3jxi1CZwNEucz07D3nOw',.88)],'zainab':[('gie','oY2R1uwdLgzzd4CTREYh',.87),('ais','qAJVXEQ6QgjOQ25KuoU8',.85),('sya','R5Pj1vxNktCtsUcB5HTK',.86)]}
def tts(j):
    w,(n,v,p)=j
    try:d=post(f'text-to-speech/{v}?output_format=mp3_44100_128',{'text':TAG[w]+T[w],'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':.5,'similarity_boost':.9}})
    except urllib.error.HTTPError as e:return w,n,e.code,e.read()[:200]
    open(f'vt/{w}_{n}_raw.mp3','wb').write(d)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vt/{w}_{n}_raw.mp3','-af',f'rubberband=pitch={p}:formant=shifted:pitchq=quality,bass=g=2:f=150,treble=g=-2:f=6000',f'vt/{w}_{n}.mp3'],check=True);return w,n,'ok'
with cf.ThreadPoolExecutor(3) as x:
    a=[x.submit(design,w) for w in T]+[x.submit(tts,(w,c)) for w in C for c in C[w]]
    for r in a:print(*r.result())
