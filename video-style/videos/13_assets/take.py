"""One long take per character: a Malaysian warm-up sentence first (cut off later), then every line. Timestamps give the cut points."""
import os,json,urllib.request,urllib.error,base64,sys,concurrent.futures as cf
WARM={'hakim':'Eh, korang dah makan ke belum? Jom lah kita balik rumah dulu, dah lewat sangat ni.','lina':'Eh, abang dah makan ke belum? Lina ada masak lauk sikit tadi, kat bawah tudung saji tu.','adam':'Ibu, Adam dah siap kerja sekolah tadi! Boleh tak Adam nak main kat luar kejap?'}
LINES={'hakim':['Tiga ribu ringgit.','Setahun aku tunggu hari ni.','Tahun ni, aku nak bagi anak-anak aku semuanya.','Tahun ni, kita pergi!','Sekali setahun, Lina. Takkan itu pun tak boleh?','Abang kerja siang malam. Tapi abang... tetap tak mampu.'],
'lina':['Abang... simpanan kita tinggal lapan puluh ringgit.','Lina tak halang, bang. Lina cuma... takut.','Bulan lepas, Aisyah demam. Lina pinjam duit jiran.','Abang tak tahu, kan?'],
'adam':['Ayah! Kawan-kawan Adam semua pergi bercuti. Kita bila?','Ayah... ibu... gaduh sebab Adam ke?']}
V={'imran':'3jxi1CZwNEucz07D3nOw','faizal':'Wc6X61hTD7yucJMheuLN','hasnan':'C1gMsiiE7sXAt59fmvYg','adli':'tU0GyEckane0XuHHCxUb','shazrina':'15Y62ZlO8it2f5wduybx','athira':'oEZpMJlUtc4SgOQhffCT','endun':'hkB0af0Ndz1TEYfNMMLJ','aisyah':'qKNMkrcmsdf29T6K7Dbu'}
def go(j):
    who,v,mode=j;name=f'{who}_{v}_{mode}'
    if os.path.exists(name+'.json'):return name,'have it'
    sep=' ... ' if mode=='v3' else '\n\n'
    text=sep.join([WARM[who]]+LINES[who])
    b={'text':text,'model_id':'eleven_v3' if mode=='v3' else 'eleven_multilingual_v2','voice_settings':{'stability':1.0 if mode=='v3' else .6,'similarity_boost':.9}}
    if mode=='v3':b['language_code']='ms'
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[v]}/with-timestamps?output_format=mp3_44100_128',json.dumps(b).encode(),{'Content-Type':'application/json'})
    try:d=json.load(urllib.request.urlopen(r,timeout=100))
    except urllib.error.HTTPError as e:return name,e.code,e.read()[:200]
    open(name+'.mp3','wb').write(base64.b64decode(d['audio_base64']));al=d['alignment'];pos=len(WARM[who])+len(sep);cut=[]
    for l in LINES[who]:
        assert text[pos:pos+len(l)]==l;cut.append([al['character_start_times_seconds'][pos],al['character_end_times_seconds'][pos+len(l)-1],l]);pos+=len(l)+len(sep)
    json.dump({'cuts':cut,'text':text,'al':al},open(name+'.json','w'),ensure_ascii=False);return name,round(cut[-1][1],1)
if __name__=='__main__':
    J=[('hakim',v,m) for v in('imran','faizal','hasnan','adli') for m in('v3','v2')]+[('lina',v,m) for v in('shazrina','athira','endun') for m in('v3','v2')]+[('adam',v,m) for v in('athira','aisyah') for m in('v3','v2')]
    with cf.ThreadPoolExecutor(2) as x:
        for r in x.map(go,J):print(*r)
