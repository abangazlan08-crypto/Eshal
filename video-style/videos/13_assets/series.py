"""Whole-series takes: every line of a character (Ep 1-8) in one ElevenLabs v3 take. '|' marks a phrase break used for lip sync."""
import json,os,sys,urllib.request,urllib.error,base64,concurrent.futures as cf
WARM={'hakim':'Eh, korang dah makan ke belum? Jom lah kita balik rumah dulu, dah lewat sangat ni.','lina':'Eh, abang dah makan ke belum? Lina ada masak lauk sikit tadi, kat bawah tudung saji tu.','adam':'Ibu, Adam dah siap kerja sekolah tadi! Boleh tak Adam nak main kat luar kejap?','aisyah':'Ibu, Aisyah nak main dengan arnab ni kejap, boleh tak? Lepas tu Aisyah tidur lah.','mudah':'Eh mak, saya dah balik ni. Mak dah makan ke belum? Hari ni panas betul lah kat luar tu.',**{m:'Eh, dah balik ke? Pergilah makan dulu, mak dah masak lauk kegemaran kau tu.' for m in('makg','maks','maka')},'azlan':'[calm] [softly] [slowly] Eh, dah sampai pun. Duduklah dulu, kita minum teh sama-sama kat sini.','eza':'[calm] [softly] [slowly] Eh, dah sampai pun. Jemput duduk, minum dulu ya, tak payah kelam-kabut.','danial':'Eh bang, jom lah kita pergi minum kat kedai depan tu dulu!'}
V={'hakim':'Wc6X61hTD7yucJMheuLN','lina':'hkB0af0Ndz1TEYfNMMLJ','adam':'oEZpMJlUtc4SgOQhffCT','aisyah':'qKNMkrcmsdf29T6K7Dbu','mudah':'Wc6X61hTD7yucJMheuLN','makg':'oY2R1uwdLgzzd4CTREYh','maks':'vRaj2Gd0mefB1EU96ua2','maka':'R5Pj1vxNktCtsUcB5HTK','azlan':'BO1AJYTNKphyFp6mLxMO','eza':'QAxDjRZY5mMYjaGPa3kW','danial':'EBcl5GsPmfWhi90pR47i'}
L={'hakim':[('1a','Tiga ribu ringgit.'),('1b','Setahun aku tunggu hari ni.'),('1c','Tahun ni, |aku nak bagi anak-anak aku |semuanya.'),('1d','Tahun ni, |kita pergi!'),
('2a','Sekali setahun, Lina. |Takkan itu pun tak boleh?'),('2b','Abang kerja siang malam. |Tapi abang... |tetap tak mampu.'),
('3a','Satu tekan je. |Anak-anak aku mesti gembira.'),('3b','Hadiah yang saya mahu. |Oleh Adam.'),('3c','Basikal... |dia potong. |Bercuti... |pun dia potong.'),('3d','Yang tinggal cuma satu.'),('3e','Kasut baru... |untuk ayah.'),
('4a','Ya Allah, ambillah apa saja. |Jangan anak aku.'),('4b','Kalau malam ni berlaku minggu lepas, |aku nak bayar dengan apa?'),('4c','Aku sibuk nak raikan mereka. |Aku lupa nak lindungi mereka.'),
('5a','Kotak ni kosong sejak umur aku lapan belas.'),('5b','Aku janji nak ganti. |Tapi mak pergi dulu.'),
('6a','Adam... |Adam tak makan ke kat sekolah?'),('6b','Maafkan ayah. |Ayah pun nak belajar menyimpan.'),
('7a','Saya malu, bang. |Duit saya tak banyak.'),('7b','Mak saya jual cincin dia, |untuk sekolahkan saya.'),('7c','Untuk anak-anak saya.'),
('8a','Yang ini pula, |simpanan ayah untuk Adam dan Aisyah.'),('8b','Mak... |kotak ni dah tak kosong.')],
'lina':[('1a','Abang... |simpanan kita tinggal lapan puluh ringgit.'),('2a','Lina tak halang, bang. |Lina cuma... |takut.'),('2b','Bulan lepas, Aisyah demam. |Lina pinjam duit jiran.'),('2c','Abang tak tahu, kan?'),('4a','Abang! |Aisyah sesak nafas!'),('8a','Daripada tin biskut Adam. |Lina tambah sikit.')],
'adam':[('1a','Ayah! |Kawan-kawan Adam semua pergi bercuti. |Kita bila?'),('2a','Ayah... |ibu... |gaduh sebab Adam ke?'),('6a','Ayah, ini duit Adam. |Cukup tak untuk kasut ayah?'),('6b','Makan. |Adam simpan sikit je.'),('6c','Nenek cakap, |kalau kita sayang orang, |kita simpan untuk dia.'),('8a','Ayah, ini percutian paling best!'),('8b','Macam nenek buat untuk ayah?')],
'aisyah':[('4a','Ayah, |jangan nangis. |Aisyah dah okey.')],'mudah':[('5a','Tak apalah, mak. |Kita bukannya ada duit.'),('5b','Mak... |mana cincin arwah ayah?')],**{m:[('5a','Pergi belajar. |Mak ada simpanan.'),('5b','Cincin boleh dicari. |Masa depan kau, |mana nak cari?')] for m in('makg','maks','maka')},'azlan':[('7a','Encik Hakim, |menyimpan bukan tentang banyak. |Tentang bila kita mula.'),('7b','Harga emas ada naik, |ada turun. |Jadi, simpan untuk jangka masa panjang, Encik Hakim.'),('8a','Nak simpan emas?')],
'eza':[('7a','Encik Hakim, |kita bahagi tiga. |Tunai untuk kecemasan. |Sikit untuk raikan keluarga. |Selebihnya, |simpan emas.'),('8a','Hubungi kami hari ini.')],'danial':[('1a','Abang Hakim! |Bonus dah masuk!'),('6a','Bang, saya kenal orang yang boleh tolong.')]}
def go(j):
    who,n=j;name=f'{who}_t{n}'
    if os.path.exists(name+'.json'):return name,'have it'
    text=WARM[who];ph=[]
    for k,l in L[who]:
        text+=' ... '
        for i,p in enumerate(l.split('|')):ph.append([f'{who}_{k}{i+1}',len(text),len(text)+len(p.rstrip()),p.rstrip()]);text+=p
    b={'text':text,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':1.0,'similarity_boost':.9}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[who]}/with-timestamps?output_format=mp3_44100_128',json.dumps(b).encode(),{'Content-Type':'application/json'})
    try:d=json.load(urllib.request.urlopen(r,timeout=280))
    except urllib.error.HTTPError as e:return name,e.code,e.read()[:200]
    open(name+'.mp3','wb').write(base64.b64decode(d['audio_base64']));al=d['alignment'];assert ''.join(al['characters'])==text
    json.dump([[n,al['character_start_times_seconds'][a],al['character_end_times_seconds'][b-1],t] for n,a,b,t in ph],open(name+'.json','w'),ensure_ascii=False);return name,len(text),round(al['character_end_times_seconds'][-1],1)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(3) as x:
        for r in x.map(go,[(w,n) for n in(1,2) for w in (sys.argv[1:] or ('hakim','lina','adam','danial'))]):print(*r)
