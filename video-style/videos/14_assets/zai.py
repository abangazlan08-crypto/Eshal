import json,urllib.request,urllib.error,concurrent.futures as cf
exec(open('chk.py').read().split('def stt')[0])
T="Eh, abang dah balik? Nab ada simpan kuih sikit untuk abang tu. ... Telekung ni Nab simpan untuk ke sana. ... Bang... kita dah tak payah tengok gambar."
V={'gierose':'oY2R1uwdLgzzd4CTREYh','syalala':'vRaj2Gd0mefB1EU96ua2','kasih':'GlqBE2PF88HyOJJBxQ9T','shazrina':'15Y62ZlO8it2f5wduybx','aishex':'qAJVXEQ6QgjOQ25KuoU8','aishdoc':'1DVmAL9GdV3a2eJEV0rS','wellness':'z1NdRG7n6lCfAj99gcgs','afifah':'UcqZLa941Kkt8ZhEEybf','vyran':'Iz6sgrDWkBkgxoO7eJ3r'}
def go(j):
    n,t=j;tag={'a':'','b':'[calm] [softly] [slowly] '}[t];f=f'vt/z_{n}_{t}.mp3'
    import os
    if os.path.exists(f):return n,t,*pitch(f)
    try:d=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[n]}?output_format=mp3_44100_128',json.dumps({'text':tag+T,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':1.0,'similarity_boost':.9}}).encode(),{'Content-Type':'application/json'}),timeout=100).read()
    except urllib.error.HTTPError as e:return n,t,e.code,e.read()[:150]
    open(f,'wb').write(d);return n,t,*pitch(f)
with cf.ThreadPoolExecutor(2) as x:
    for r in sorted(x.map(go,[(n,t) for n in V for t in 'ab']),key=lambda r:r[2]):print(*r)
print('zainab_d2 raw',pitch('vt/zainab_d2.mp3'))
