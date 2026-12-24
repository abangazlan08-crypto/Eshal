import json,urllib.request,urllib.error,concurrent.futures as cf,subprocess
A='BO1AJYTNKphyFp6mLxMO';E='QAxDjRZY5mMYjaGPa3kW'
DAN={'ijam':'EBcl5GsPmfWhi90pR47i','adli':'tU0GyEckane0XuHHCxUb','hafiz':'LkSPBLr5WF7APTCqF4ZJ'}
C='[calm] [softly] [slowly] '
H={'imran':'3jxi1CZwNEucz07D3nOw','faizal':'Wc6X61hTD7yucJMheuLN'}
LI={'shazrina':'15Y62ZlO8it2f5wduybx'}
K={'athira':'oEZpMJlUtc4SgOQhffCT'}
L=[('1_danial','EBcl5GsPmfWhi90pR47i','[excited] Abang Hakim! Bonus dah masuk!',.5)]
for n,v in H.items():
    L+=[('2_hakim_'+n,v,'[emotional] [softly] Tiga ribu ringgit. ... Setahun aku tunggu hari ni.',.5),('3_hakim_'+n,v,'[warm] [softly] Tahun ni, aku nak bagi anak-anak aku... semuanya.',.5),('5_hakim_'+n,v,'[warm] [happy] Tahun ni... kita pergi!',.5)]
for n,v in LI.items():L+=[('6_lina_'+n,v,'[sad] [softly] [slowly] Abang... simpanan kita, tinggal lapan puluh ringgit.',.5)]
for n,v in K.items():L+=[('4_adam_'+n,v,"[childlike] [excited] Ayah! Kawan-kawan Adam semua pergi bercuti. Kita bila?",.5)]
def go(l):
    n,v,t,s=l
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',json.dumps({'text':t,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':s,'similarity_boost':0.9}}).encode(),{'Content-Type':'application/json'})
    try: open(n+'.mp3','wb').write(urllib.request.urlopen(r,timeout=50).read())
    except urllib.error.HTTPError as e: return n,e.code,e.read()[:300]
    return n,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',n+'.mp3'],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(go,L):print(*r)
