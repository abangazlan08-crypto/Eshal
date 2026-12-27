import json
C={"title":"Seratus Gram","sub":"Episod 1: Gambar di Pondok Jaga","next":"Episod 2: Satu Gram",
"cuts":[["g1s1b",0,4.88],["g1s1b",4.96,9.12],["g1s1b",9.25,14.9],["g1s2r",0.1,5.95],["g1s2r",6.12,10.0],["g1hand",0.3,4.2],
["g1s3",0.05,4.5],["g1s3",4.65,7.48],["g1s3c",0.05,6.2],["g1s4b",0.4,4.5],["g1s4c",5.9,12.9],["g1s5",4.1,9.12],["g1s5",9.25,14.9],["g1s6b",7.8,9.85],["g1s6b",0.05,4.5],["g1s6b",10.0,14.95]],
"vo":[["g1s1b",5.4,"s_osman_1a",0,9,"Dua puluh lima tahun, / gambar ni saja yang saya tengok."],["g1s2r",0.55,"s_farid_1a",0,9,"Pak Man, gaji kita ni, / nak pergi haji macam mana?"],
["g1s3c",0.70,"s_zainab_1a",0,9,"Tak sakit pun, bang. / Nab buat ni sikit-sikit je."],["g1s4c",7.55,"s_zainab_1b",0,9,"Telekung ni / Nab simpan untuk ke sana. / Dah kuning, bang."],
["g1s5",5.2,"s_osman_1b",0,9,"Kita dah lama daftar. / Yang tak ada, cuma duitnya."],["g1s6b",3.65,"s_osman_1c",0,9,"Ya Allah... / bagi saya jalan."]],
"mute":[["g1s1b",-1,30],["g1s2r",-1,30],["g1s3c",-1,30],["g1s4b",4.55,30],["g1s4c",-1,30],["g1s6b",-1,30]],"room":{},"gain":{},
"beds":[[0,5,"g1s1",5.2,9.4,-33],[6,12,"g1s3",7.2,12.2,-45],[13,15,"g1s6b",0.3,4.5,-42]]}
json.dump(C,open('ep1.json','w'),ensure_ascii=False)
