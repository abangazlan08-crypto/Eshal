"""Series 14 whole-series takes: every line of a character (Ep 1-6) in one ElevenLabs v3 take. '|' = phrase break. Never re-record single lines."""
import json,os,sys,subprocess,urllib.request,urllib.error,base64,concurrent.futures as cf
OT='[elderly man] [hoarse] [low voice] [slowly] '
WARM={'osman':OT+'Eh, dah makan ke belum? Duduklah dulu, hujan lebat lagi kat luar tu.','zainab':'Eh, abang dah balik? Nab ada simpan kuih sikit untuk abang tu.','farid':'Eh Pak Man, jom lah minum dulu, awal lagi ni!','azlan':'[calm] [softly] [slowly] Eh, dah sampai pun. Duduklah dulu, kita minum teh sama-sama kat sini.','eza':'[calm] [softly] [slowly] Eh, dah sampai pun. Jemput duduk, minum dulu ya, tak payah kelam-kabut.'}
V={'osman':'SrWU271vZiNf2mrBhzL5','zainab':'Iz6sgrDWkBkgxoO7eJ3r','farid':'lMSqoJeA0cBBNA9FeHAs','azlan':'BO1AJYTNKphyFp6mLxMO','eza':'QAxDjRZY5mMYjaGPa3kW'}
L={'osman':[('1a','Dua puluh lima tahun, |gambar ni saja yang saya tengok.'),('1b','Kita dah lama daftar. |Yang tak ada, cuma duitnya.'),('1c','Ya Allah... |bagi saya jalan.'),
('2a','Saya Osman. |Nak. |Tapi saya ni pengawal saja.'),('2b','Kecilnya, Nab.'),
('3a','Gaji masuk, simpan dulu. |Setiap bulan.'),('3b','Ini masih boleh dengar suara Mak Cik kamu.'),('3c','Saya tak kisah makan ni setiap hari |demi tabungan haji kami.'),('3d','Penat. |Tapi tak menyesal.'),
('4a','Untuk haji.'),('4b','Nab! |Nab!'),('4c','Abang nak jual semua emas ni. |Haji boleh tunggu. |Nab tak boleh.'),
('5a','Lima tahun. |Lutut dah lain, niat masih sama.'),('5b','Jangan berhenti.'),('5c','Tak cukup lagi, Nab. |Enam gram.'),
('6a','Seratus, Nab. |Seratus.'),('6b','Sekarang, giliran kamu pula.')],
'zainab':[('1a','Tak sakit pun, bang. |Nab buat ni sikit-sikit je.'),('1b','Telekung ni Nab simpan untuk ke sana. |Dah kuning, bang.'),('2a','Ini untuk Mekah, bang.'),('2b','Berapa lama, Puan Eza?'),('2c','Tapi dah mula, bang.'),
('3a','Baju lama ni masih sayang pada kita, bang.'),('3b','Penat, bang?'),('4a','Jangan, bang. |Duit kecemasan kita ada. |Puan Eza dah pesan.'),('4b','Bulan ni pun, jangan tinggal.'),
('5a','Bang... |nama kita.'),('5b','Bang, Nab ada simpan sesuatu.'),('6a','Duit kuih. |Sikit-sikit. |Enam gram.'),('6b','Bang... |kita dah tak payah tengok gambar.')],
'farid':[('1a','Pak Man, |gaji kita ni, nak pergi haji macam mana?'),('3a','Tukarlah, Pak Man. |Ansuran saja.'),('4a','Pak Man, emas jatuh! |Jual cepat!'),('5a','Pak Man, saya dah mula. |Satu gram.')],
'azlan':[('2a','Encik nak ke Mekah?'),('2b','Encik Osman, simpan emas tak perlu tunggu gaji besar. |Mula dengan satu gram.'),('2c','Mungkin lima tahun. |Harga emas ada naik, ada turun. |Yang penting, jangan berhenti.'),('4a','Encik Osman simpan untuk minggu ni, atau untuk haji?'),('6a','Encik Osman yang buat semua ni. |Kami cuma tunjuk jalan.'),('6b','Nak simpan emas?')],
'eza':[('2a','Gaji masuk, simpan dulu. |Baki, baru belanja. |Dan asingkan tunai untuk kecemasan.'),('6a','Hubungi kami hari ini.')]}
def go(j):
    who,n=j;name=f'{who}_t{n}'
    if os.path.exists(name+'.json'):return name,'have it'
    text=WARM[who];ph=[]
    for k,l in L[who]:
        text+=' ... '
        for i,p in enumerate(l.split('|')):ph.append([f'{who}_{k}{i+1}',len(text),len(text)+len(p.rstrip()),p.rstrip()]);text+=p
    b={'text':text,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':1.0 if who!='osman' or n>3 else .5,'similarity_boost':.9}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[who]}/with-timestamps?output_format=mp3_44100_128',json.dumps(b).encode(),{'Content-Type':'application/json'})
    try:d=json.load(urllib.request.urlopen(r,timeout=280))
    except urllib.error.HTTPError as e:return name,e.code,e.read()[:200]
    raw=name+('_raw' if who=='osman' else '')+'.mp3';open(raw,'wb').write(base64.b64decode(d['audio_base64']))
    if who=='osman':subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af','rubberband=pitch=.9:formant=shifted:pitchq=quality,bass=g=2:f=150,treble=g=-2:f=6000','-b:a','160k',name+'.mp3'],check=True)   # approved voice 5
    al=d['alignment'];assert ''.join(al['characters'])==text
    json.dump([[n,al['character_start_times_seconds'][a],al['character_end_times_seconds'][b-1],t] for n,a,b,t in ph],open(name+'.json','w'),ensure_ascii=False);return name,len(text),round(al['character_end_times_seconds'][-1],1)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(2) as x:
        for r in x.map(go,[(w,n) for n in(1,2,3) for w in (sys.argv[1:] or L)]):print(*r)
