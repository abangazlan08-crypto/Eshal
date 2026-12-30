"""Series 15 whole-series takes: every line of a character (Ep 1-3) in one ElevenLabs v3 take. Run in work/15_iman/vs. Never re-record single lines."""
import json,os,sys,urllib.request,urllib.error,base64,concurrent.futures as cf
WARM={'haziq':'Eh, dah makan ke belum? Jom duduk dulu, hujan lebat lagi kat luar tu.','nadia':'Eh, abang dah balik? Nadia ada masak sikit tadi, jom makan sama-sama.','iman':'Eh mama, dah balik? Iman dah siap kemas rumah tadi, jom makan.','kecil':'Eh mama, dah balik ke? Iman dah siap kerja sekolah tadi tau!','azlan':'[calm] [softly] [slowly] Eh, dah sampai pun. Duduklah dulu, kita minum teh sama-sama kat sini.','eza':'[calm] [softly] [slowly] Eh, dah sampai pun. Jemput duduk, minum dulu ya, tak payah kelam-kabut.'}
V={'haziq':'NHFTLozDZneDWyQjRGAO','nadia':'UcqZLa941Kkt8ZhEEybf','iman':'INmScOFtmeMGA4p0XRr1','kecil':'GRrjXNxBiQvkZ37pgMw0','azlan':'BO1AJYTNKphyFp6mLxMO','eza':'QAxDjRZY5mMYjaGPa3kW'}
L={'haziq':[('1a','Gaji masuk! |Jom, reward diri.'),('1b','Tinggal ni je? |Takpe, bulan depan baru simpan.'),('1c','Tak ada.'),('1d','Assalamualaikum, Iman. |Ini ayah.'),('1e','Setiap bulan saya reward diri. |Untuk dia, satu apa pun tak ada.'),
('2a','Korang pergilah dulu. |Aku dah janji dengan anak aku.'),('2b','Boleh guna lagi. |Reward abang, kemudian.'),('2c','Syarikat tutup, Nadia.'),('2d','Kita jual emas Iman sikit?'),('2e','Sepuluh bulan, sepuluh kotak kosong. |Tapi satu gram pun kami tak jual.'),('2f','Satu gram, Nadia. |Kita sambung.'),('2g','Nanti bila Iman dah tinggi macam mama, |ayah cerita.'),
('3a','Iman dah tinggi macam mama. |Ayah dah janji nak cerita.'),('3b','Satu gram sebulan. |Sejak Iman lahir.'),('3c','Setiap tahun, empat puluh gram. |Emas itu dah buat kerjanya.'),('3d','Tahniah, Iman. |Tak ada satu pun hutang belajar.')],
'nadia':[('1a','Kerja penat-penat, |mestilah enjoy.'),('1b','Abang... |kita nak jadi tiga orang.'),('1c','Simpanan kita ada berapa, bang?'),('1d','Mulai bulan ni, Iman dulu. |Kita kemudian.'),('1e','Satu gram, Iman. |Lagi seratus sembilan puluh sembilan.'),
('2a','Tak nak tukar telefon, bang?'),('2b','Kita tetap berjalan. |Cuma simpan dulu, baru jalan.'),('2c','Kita pergi pantai dulu, ya?'),('2d','Jangan, bang. |Tunai kecemasan kita ada. |Memang untuk hari macam ni.'),
('3a','Kita pergi pantai. |Iman seronok tak?'),('3b','Belajar betul-betul. |Yang lain, ayah dan mama dah sediakan.'),('3c','Ni lebihannya. |Empat puluh gram. |Modal permulaan Iman.')],
'iman':[('3a','Kalau Iman dapat masuk universiti, |kita mampu ke, mama?'),('3b','Iman buat pinjaman je. |Tak nak susahkan ayah dengan mama.'),('3c','Sebab ni kita tak pergi Jepun?'),('3d','Seronok sangat.'),('3e','Gaji pertama Iman dah masuk. |Iman dah simpan dulu. |Yang ni, reward untuk ayah dan mama.'),('3f','Terima kasih, ayah, mama. |Banyak yang ayah dan mama korbankan, |demi pelajaran Iman.')],
'kecil':[('2a','Mama, kawan Iman pergi Jepun. |Kita bila?'),('2b','Ayah, nombor ni untuk apa?')],
'azlan':[('1a','Sasarkan dua ratus gram. |Encik Haziq ada lapan belas tahun. |Satu gram sebulan.'),('1b','Emas ada naik, ada turun. |Yang penting, jangan berhenti.'),('2a','Tertinggal bukan gagal, Encik Haziq. |Sambung saja semula.'),('3a','Nak simpan emas?')],
'eza':[('1a','Sediakan tunai kecemasan dulu, Puan Nadia. |Lepas tu, baru simpan untuk Iman.'),('3a','Hubungi kami hari ini.')]}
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
    open(name+'.mp3','wb').write(base64.b64decode(d['audio_base64']))
    al=d['alignment'];assert ''.join(al['characters'])==text
    json.dump([[n,al['character_start_times_seconds'][a],al['character_end_times_seconds'][b-1],t] for n,a,b,t in ph],open(name+'.json','w'),ensure_ascii=False);return name,len(text),round(al['character_end_times_seconds'][-1],1)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(3) as x:
        for r in x.map(go,[(w,n) for w in (sys.argv[1:] or L) for n in map(int,os.environ.get('TAKES','1,2,3').split(','))]):print(*r)
