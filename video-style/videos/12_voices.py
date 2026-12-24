import json,urllib.request,concurrent.futures as cf,subprocess,sys
A='BO1AJYTNKphyFp6mLxMO';E='QAxDjRZY5mMYjaGPa3kW';D='T1mr7V3bcaBm2vQhsxFG';H='LkSPBLr5WF7APTCqF4ZJ'
L=[('1_danial',D,'[excited] Abang Azlan! Kak Eza! Gaji pertama saya dah masuk!'),
('1_danial_alt',H,'[excited] Abang Azlan! Kak Eza! Gaji pertama saya dah masuk!'),
('2_danial',D,'[excited] Telefon baru, kasut baru, motor baru. Semua saya nak beli!'),
('3a_azlan',A,'[calm] Simpan berapa?'),
('3b_danial',D,'[hesitant] Err… kalau ada lebih, saya simpan.'),
('4_eza',E,'[concerned] Kalau esok motor rosak? Kalau mak ayah tiba-tiba sakit? Masa tu, nak cari duit kat mana?'),
('5_azlan',A,'[warmly] Jangan tunggu lebihan, Danial. Simpan dulu, baru belanja.'),
('6_danial',D,'[happy] Dah! Saya simpan dulu.'),
('7a_eza',E,'[warmly] Gaji pertama akan habis.'),
('7b_azlan',A,'[warmly] Tabiat menyimpan akan kekal.')]
def go(l):
    n,v,t=l
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',json.dumps({'text':t,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':0.5,'similarity_boost':0.9}}).encode(),{'Content-Type':'application/json'})
    try: open(n+'.mp3','wb').write(urllib.request.urlopen(r,timeout=50).read())
    except urllib.error.HTTPError as e: return n,e.code,e.read()[:300]
    return n,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',n+'.mp3'],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(2) as x:
    for r in x.map(go,L):print(*r)
