import json
C={"title":"Seratus Gram","sub":"Episod 6: Seratus Gram","card":0,
"cuts":[["g6six",0,4.6],["g6s1r",4.8,12.85],["g6s2d",0.1,6.2],["g6s2r",6.5,13.6],["g6tick",0,6.85],["g6s3",0.1,3.8],["g6s3r",0.9,7.6],["g6s3",10.85,14.9],["g6kpic",0,2.8],["g6s4r",1.2,8.8],["g6s4r",9.55,14.6],["g6air",0.05,5.4],["g6s6",0.1,4.3],["g6kaa",0,4.55],["g6s6r",9.15,14.5],["g6s7r",0.1,8.0]],
"vo":[["g6s1r",7.5,"s_zainab_6ap",0,9,"Duit kuih. / Sikit-sikit. / Enam gram."],["g6s2r",9.7,"s_osman_6ap",0,9,"Seratus, Nab. / Seratus."],["g6s3r",2.5,"s_azlan_6ap",0,9,"Encik Osman yang buat semua ni. / Kami cuma tunjuk jalan."],["g6s4r",5.45,"s_osman_6b",0,9,"Sekarang, / giliran kamu pula."],["g6s6r",10.55,"s_zainab_6bp",0,9,"Bang... / kita dah tak payah tengok gambar."],["g6s7r",1.5,"s_azlan_6b",0,9,"Nak simpan emas?"],["g6s7r",3.25,"s_eza_6a",0,9,"Hubungi kami hari ini."]],
"room":{},"gain":{},"dip":{5:.6,8:.5,11:.6,12:.6,15:.6},
"beds":[[0,4,"g1s3",7.2,12.2,-45],[5,7,"g3s4",5.0,10.4,-43],[8,10,"g3s4",5.0,10.4,-45],[11,11,"g6s5b",0.5,4.2,-46],[12,14,"g6s6",0.6,4.0,-46],[15,15,"g3s4",5.0,10.4,-43]]}
C["mute"]=[[c,-1,30] for c in {x[0] for x in C["cuts"]}]
json.dump(C,open('ep6.json','w'),ensure_ascii=False)
