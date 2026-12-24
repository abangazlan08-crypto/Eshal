import json,urllib.request,urllib.error,concurrent.futures as cf,subprocess
A='BO1AJYTNKphyFp6mLxMO';E='QAxDjRZY5mMYjaGPa3kW'
DAN={'ijam':'EBcl5GsPmfWhi90pR47i','adli':'tU0GyEckane0XuHHCxUb','hafiz':'LkSPBLr5WF7APTCqF4ZJ'}
C='[calm] [softly] [slowly] '
H={'imran':'3jxi1CZwNEucz07D3nOw','faizal':'Wc6X61hTD7yucJMheuLN'}
LI={'shazrina':'15Y62ZlO8it2f5wduybx'}
K={'athira':'oEZpMJlUtc4SgOQhffCT'}
HK='3jxi1CZwNEucz07D3nOw'
L=[('e3_1',HK,'[softly] [hopeful] Satu tekan je. ... Anak-anak aku mesti gembira.',.5),
('e3_2',HK,'[softly] [curious] Hadiah yang saya mahu. ... Oleh Adam.',.5),
('e3_3',HK,'[softly] [sad] Basikal... dia potong. ... Bercuti... pun dia potong.',.5),
('e3_4',HK,'[emotional] [softly] Yang tinggal, cuma satu.',.5),
('e3_5',HK,'[crying] [voice breaking] [softly] Kasut baru... ... untuk ayah.',.5)]
def go(l):
    n,v,t,s=l
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',json.dumps({'text':t,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':s,'similarity_boost':0.9}}).encode(),{'Content-Type':'application/json'})
    try: open(n+'.mp3','wb').write(urllib.request.urlopen(r,timeout=50).read())
    except urllib.error.HTTPError as e: return n,e.code,e.read()[:300]
    return n,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',n+'.mp3'],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(go,L):print(*r)
