import json,os
H=os.path.exists('g4s7r.mp4')
C={"title":"Seratus Gram","sub":"Episod 4: Ujian","next":"Episod 5: Surat",
"cuts":[["g4s1r",0.2,4.3],["g4s1r",4.45,9.0],["g4s1r",9.7,13.9],["g4s2",0.3,5.2],["g4s3r",2.9,8.8],["g4s2",6.3,8.9],["g4kaabah",0.1,2.7],["g4s2",9.6,14.8],
["g4s4z",0,4.4],["g4s4r",4.6,6.95],["g4s4r",7.1,9.9],["g4s4r",10.1,13.9],["g4s5r",0.1,4.35],["g4s5r",4.5,12.4],["g4s6r",0.2,3.8],["g4s6r",5.0,13.0]]+([["g4s7r",0.2,4.5],["g4s7r",7.6,11.95]] if H else [])+[["g4tick",0,7]],
"vo":[["g4s1r",5.0,"s_farid_4a",0,9,"Pak Man, emas jatuh! / Jual cepat!"],["g4s3r",4.12,"s_azlan_4a",0,9,"Encik Osman simpan / untuk minggu ni, / atau untuk haji?"],["g4s2",10.8,"s_osman_4a",0,9,"Untuk haji."],
["g4s4r",8.85,"s_osman_4b",0,9,"Nab! Nab!"],["g4s5r",5.7,"s_osman_4cp",0,9,"Abang nak jual / semua emas ni. / Haji boleh tunggu. / Nab tak boleh."],["g4s6r",7.45,"s_zainab_4ap",0,9,"Jangan, bang. / Duit kecemasan kita ada. / Puan Eza dah pesan."]]+([["g4s7r",9.42,"s_zainab_4b",0,9,"Bulan ni pun, / jangan tinggal."]] if H else []),
"mute":[["g4s1r",-1,30],["g4s2",-1,30],["g4s3r",-1,30],["g4s4z",-1,30],["g4s4r",-1,4.62],["g4s4r",7.0,30],["g4s5r",-1,30],["g4s6r",-1,30],["g4s7r",-1,30],["g4kaabah",-1,30]],"room":{},"gain":{},
"dip":{3:0.5,8:0.5,12:0.5,16:0.5,**({18:0.4} if H else {})},
"beds":[[0,2,"g3s4",5.0,10.4,-42],[3,11,"g1s3",7.2,12.2,-45],[12,15,"g4s5",1.0,4.2,-45],[16,18 if H else 16,"g1s3",7.2,12.2,-45]]}
json.dump(C,open('ep4.json','w'),ensure_ascii=False)
