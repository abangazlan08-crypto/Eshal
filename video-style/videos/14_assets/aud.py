import json,urllib.request,urllib.error,concurrent.futures as cf
T={'osman':"Eh, dah makan ke belum? Duduklah dulu, hujan lebat lagi kat luar tu. ... Dua puluh lima tahun, gambar ni saja yang saya tengok. ... Abang jual semua ni. Haji boleh tunggu. Nab tak boleh.",
'zainab':"Eh, abang dah balik? Nab ada simpan kuih sikit untuk abang tu. ... Telekung ni Nab simpan untuk ke sana. ... Bang... kita dah tak payah tengok gambar.",
'farid':"Eh Pak Man, jom lah minum dulu, awal lagi ni! ... Pak Man, gaji kita ni, nak pergi haji macam mana? ... Pak Man, saya dah mula. Satu gram."}
C={'osman':['TXfZrONKsgH1CoxNoMuO','C1gMsiiE7sXAt59fmvYg','SrWU271vZiNf2mrBhzL5'],'zainab':['oY2R1uwdLgzzd4CTREYh','qAJVXEQ6QgjOQ25KuoU8','R5Pj1vxNktCtsUcB5HTK'],'farid':['bmdBbywcyMlPRH2Q71jD','NHFTLozDZneDWyQjRGAO','lMSqoJeA0cBBNA9FeHAs']}
def go(j):
    w,i,v=j;b={'text':T[w],'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':1.0,'similarity_boost':.9}}
    try:d=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=200).read()
    except urllib.error.HTTPError as e:return w,i,e.code,e.read()[:200]
    open(f'vt/{w}_{i}.mp3','wb').write(d);return w,i,len(d)
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(go,[(w,i+1,v) for w in C for i,v in enumerate(C[w])]):print(*r)
