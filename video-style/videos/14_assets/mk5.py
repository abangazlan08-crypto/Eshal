import json,os
G="g5s5b" if os.path.exists('g5s5b.mp4') else None
C={"title":"Seratus Gram","sub":"Episod 5: Surat","next":"Episod 6: Seratus Gram",
"cuts":[["g5s1r",0.2,5.9],["g5s1r",10.7,14.9],["g5s2r",0.2,4.75],["g5s2r",8.6,13.4],["g5s3h",0.1,4.9],["g5s3h",5.0,13.2],["g5s4z",0.2,5.15],["g5s4",5.35,13.0]]+([[G,0.1,6.6]] if G else [])+[["g5tick",0,5.4],["g5s5r",6.0,12.9],["g5s6z",0.2,5.5],["g5s6r",7.4,14.4],["g5tin",0.1,5.2]],
"vo":[["g5s1r",1.6,"s_osman_5ap",0,9,"Lima tahun. / Lutut dah lain, / niat masih sama."],["g5s2r",1.4,"s_farid_5ap",0,9,"Pak Man, saya dah mula. / Satu gram."],["g5s2r",11.45,"s_osman_5b",0,9,"Jangan berhenti."],
["g5s3h",10.5,"s_zainab_5a",0,9,"Bang... nama kita."],["g5s5r",9.0,"s_osman_5cp",0,9,"Tak cukup lagi, Nab. / Enam gram."],["g5s6r",11.6,"s_zainab_5bp",0,9,"Bang, / Nab ada simpan sesuatu."]],
"mute":[[c,-1,30] for c in ("g5s1r","g5s2r","g5s3h","g5s4z","g5s4","g5s5r","g5s6z","g5s6r","g5tin")]+([[G,-1,30]] if G else []),"room":{},"gain":{}}
n=len(C["cuts"])
C["dip"]={4:0.5,8:0.6}
C["beds"]=[[0,3,"g3s4",5.0,10.4,-42],[4,7,"g3s4",5.0,10.4,-45],[8,n-1,"g1s3",7.2,12.2,-45]]
json.dump(C,open('ep5.json','w'),ensure_ascii=False)
