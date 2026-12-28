"""Voice auditions, Series 15. Same lines as the script, Malaysian warm-up first (cut off), one take per candidate."""
import json,os,subprocess,urllib.request,base64,concurrent.futures as cf
W={'haziq':'Eh, dah makan ke belum? Jom duduk dulu, hujan lebat lagi kat luar tu.','nadia':'Eh, abang dah balik? Nadia ada masak sikit tadi, jom makan sama-sama.','iman':'Eh mama, dah balik? Iman dah siap kemas rumah tadi, jom makan.','kecil':'Eh mama, dah balik ke? Iman dah siap kerja sekolah tadi tau!'}
T={'haziq':'Boleh guna lagi. Reward abang, kemudian. ... Tahniah, Iman. Tak ada satu pun hutang belajar.','nadia':'Mulai bulan ni, Iman dulu. Kita kemudian. ... Jangan, bang. Tunai kecemasan kita ada. Memang untuk hari macam ni.','iman':'Iman buat pinjaman je. Tak nak susahkan ayah dengan mama. ... Gaji pertama Iman dah masuk. Iman dah simpan dulu.','kecil':'Mama, kawan Iman pergi Jepun. Kita bila? ... Ayah, nombor ni untuk apa?'}
C=[('haziq',1,'tU0GyEckane0XuHHCxUb'),('haziq',2,'NHFTLozDZneDWyQjRGAO'),('haziq',3,'kvB9tG8H2c9UDMFKzfYe'),('nadia',1,'UcqZLa941Kkt8ZhEEybf'),('nadia',2,'GlqBE2PF88HyOJJBxQ9T'),('nadia',3,'hkB0af0Ndz1TEYfNMMLJ'),('iman',1,'INmScOFtmeMGA4p0XRr1'),('iman',4,'vzENlyfJ5X29uOlVQMWY'),('iman',2,'oEZpMJlUtc4SgOQhffCT'),('iman',3,'z1NdRG7n6lCfAj99gcgs'),('kecil',1,'qKNMkrcmsdf29T6K7Dbu'),('kecil',2,'iHhlCVnG0eGUNtDlEX1c'),('kecil',3,'GRrjXNxBiQvkZ37pgMw0')]
os.makedirs('vt',exist_ok=True)
def go(c):
    w,n,v=c;t=W[w]+' ... '+T[w];o=f'vt/{w}_{n}.mp3'
    if os.path.exists(o):return o
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128',json.dumps({'text':t,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':1.0,'similarity_boost':.9}}).encode(),{'Content-Type':'application/json'})
    try:d=json.load(urllib.request.urlopen(r,timeout=200))
    except Exception as e:return c,getattr(e,'code',e)
    open(o+'.raw','wb').write(base64.b64decode(d['audio_base64']));s=d['alignment']['character_start_times_seconds'][len(W[w])+5]
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,s-.08)),'-i',o+'.raw','-af','afade=in:d=0.05','-b:a','160k',o],check=True)
    return o,round(d['alignment']['character_end_times_seconds'][-1]-s,1)
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(go,C):print(r)
