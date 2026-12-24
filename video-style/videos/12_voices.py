import json,urllib.request,urllib.error,concurrent.futures as cf,subprocess
A='BO1AJYTNKphyFp6mLxMO';E='QAxDjRZY5mMYjaGPa3kW'
DAN={'ijam':'EBcl5GsPmfWhi90pR47i','adli':'tU0GyEckane0XuHHCxUb','hafiz':'LkSPBLr5WF7APTCqF4ZJ'}
C='[calm] [softly] [slowly] '
L=[('3a_azlan',A,C+'Simpan... berapa?',1.0),
('4_eza',E,C+'Kalau esok motor rosak? ... Kalau mak ayah tiba-tiba sakit? ... Masa tu, nak cari duit kat mana?',1.0),
('5_azlan',A,C+'Jangan tunggu lebihan, Danial. ... Simpan dulu, baru belanja.',1.0),
('7a_eza',E,C+'Gaji pertama akan habis.',1.0),
('7b_azlan',A,C+'Tabiat menyimpan akan kekal.',1.0)]
for k,v in DAN.items():
    L+=[(f'1_danial_{k}',v,'[excited] Abang Azlan! Kak Eza! Gaji pertama saya dah masuk!',.5),
        (f'2_danial_{k}',v,'[excited] Telefon baru, kasut baru, motor baru. Semua saya nak beli!',.5),
        (f'3b_danial_{k}',v,'[hesitant] Err… kalau ada lebih, saya simpan.',.5),
        (f'6_danial_{k}',v,'[happy] Dah! Saya simpan dulu.',.5)]
def go(l):
    n,v,t,s=l
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',json.dumps({'text':t,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':s,'similarity_boost':0.9}}).encode(),{'Content-Type':'application/json'})
    try: open(n+'.mp3','wb').write(urllib.request.urlopen(r,timeout=50).read())
    except urllib.error.HTTPError as e: return n,e.code,e.read()[:300]
    return n,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',n+'.mp3'],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(go,L):print(*r)
