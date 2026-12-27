import json
C={"title":"Seratus Gram","sub":"Episod 3: Bawah Kemampuan","next":"Episod 4: Ujian",
"cuts":[["g3s1b",0.1,6.9],["g3s1",7.6,13.6],["g3s2r",0.3,4.48],["g3s2r",4.6,7.3],["g3s2r",8.8,14.2],["g3s3",0,4.54],["g3s3",4.62,6.83],["g3s3w",7.0,12.9],
["g3s4r",0.1,4.33],["g3s4b",0.4,4.9],["g3s4r",9.3,14.25],["g3s5",0.3,5.16],["g3s5",5.25,8.66],["g3s5",8.76,14.0],["g3s6",0.2,5.04],["g3s6",5.6,8.0],["g3s6r",8.2,12.6],["g3tick",0,7]],
"vo":[["g3s1",8.5,"s_osman_3a",0,9,"Gaji masuk, simpan dulu. / Setiap bulan."],["g3s2r",1.3,"s_farid_3a",0,9,"Tukarlah, Pak Man. / Ansuran saja."],
["g3s2r",10.05,"s_osman_3b",0,9,"Ini masih boleh dengar / suara Mak Cik kamu."],["g3s3w",8.0,"s_osman_3c",0,9,"Saya tak kisah / makan ni setiap hari / demi tabungan haji kami."],
["g3s4r",10.87,"s_zainab_3a",0,9,"Baju lama ni / masih sayang pada kita, bang."],["g3s6",6.65,"s_zainab_3b",0,9,"Penat, bang?"],["g3s6r",9.15,"s_osman_3d",0,9,"Penat. / Tapi tak menyesal."]],
"mute":[["g3s1b",-1,30],["g3s1",-1,30],["g3s2r",-1,30],["g3s4r",-1,30],["g3s4b",-1,30],["g3s5",-1,30],["g3s6",-1,30],["g3s6r",-1,30]],"room":{},"gain":{},
"dissolve":{1:1.2},"dip":{2:0.4,5:0.5,8:0.5,11:0.5,17:0.4},
"beds":[[0,4,"g1s3",7.2,12.2,-45],[5,10,"g3s4",5.0,10.4,-42],[11,16,"g1s1",5.2,9.4,-33],[17,17,"g1s3",7.2,12.2,-45]]}
json.dump(C,open('ep3.json','w'),ensure_ascii=False)
