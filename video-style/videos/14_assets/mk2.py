import json
C={"title":"Seratus Gram","sub":"Episod 2: Satu Gram","next":"Episod 3: Bawah Kemampuan",
"cuts":[["g2s1",0,4.66],["g2s1",4.75,8.0],["g2s1",9.0,14.95],["g2s2g",0.3,4.33],["g2s3r",0.05,6.4],["g2s6",0.2,5.4],["g2s2g",6.5,12.5],
["g2s4g",0.02,6.48],["g2s3r",10.2,13.3],["g2s4g",6.62,12.86],["g2s5",0,2.95],["g2s5",4.95,7.32],["g2s5",7.44,10.98],["g2tick",0,6.2]],
"vo":[["g2s1",12.22,"s_zainab_2a",0,9,"Ini untuk Mekah, bang."],["g2s2g",2.8,"s_azlan_2a",0,9,"Encik nak ke Mekah?"],
["g2s3r",0.65,"s_osman_2a",0,9,"Saya Osman. Nak. / Tapi saya ni pengawal saja."],["g2s2g",7.45,"s_azlan_2b",0,9,"Encik Osman, simpan emas / tak perlu tunggu gaji besar. / Mula dengan satu gram."],
["g2s4g",0.20,"s_eza_2a",0,9,"Gaji masuk, simpan dulu. / Baki, baru belanja. / Dan asingkan tunai / untuk kecemasan."],["g2s3r",11.55,"s_zainab_2b",0,9,"Berapa lama, Puan Eza?"],
["g2s4g",7.0,"s_azlan_2c",0,9,"Mungkin lima tahun. / Harga emas ada naik, ada turun. / Yang penting, jangan berhenti."],
["g2s5",5.75,"s_osman_2b",0,9,"Kecilnya, Nab."],["g2s5",8.25,"s_zainab_2c",0,9,"Tapi dah mula, bang."]],
"mute":[["g2s1",8.05,30],["g2s2g",-1,30],["g2s3r",-1,30],["g2s4g",-1,30],["g2s5",-1,30]],"room":{},"gain":{},
"beds":[[0,9,"g2s3",5.6,12.2,-42],[10,13,"g1s3",7.2,12.2,-45]]}
json.dump(C,open('ep2.json','w'),ensure_ascii=False)
