import json,os
c={"title":"Kotak Cincin Mak","sub":"Episod 8: Kotak Yang Terisi","card":0,
"cuts":[["e8s1",.1,4.9],["e8s1",5.6,9.0],["e8s1v",10.2,14.15],["e8s2",.1,3.95],["e8s2",4.1,6.3],["e8s2",6.45,10.85],["e8s2",11.35,15.0],["e8s3",.1,2.95],["e8s3h",3.1,8.45],["e8box2",.45,2.75],["e8boxc",2.6,4.6],["e8s3a",11.0,14.4],["e8s4",.1,4.5],["e8s4",4.65,8.8],["e8s4",8.95,14.6]],
"vo":[["e8s1v",11.42,"s_adam_8a1",0,9,"Ayah, ini percutian / paling best!"],["e8s2",7.08,"s_lina_8a1",0,9,"Daripada tin biskut Adam."],["e8s2",9.5,"s_lina_8a2",0,9,"Lina tambah sikit."],["e8s3h",3.65,"s_hakim_8a1",0,9,"Yang ini pula,"],["e8s3h",5.2,"s_hakim_8a2",0,9,"simpanan ayah untuk / Adam dan Aisyah."],["e8s3a",12.6,"s_adam_8b1",0,9,"Macam nenek buat / untuk ayah?"],["e8s4",2.9,"s_hakim_8b1",0,9,"Mak..."],["e8s4",5.4,"s_hakim_8b2",0,9,"kotak ni dah tak kosong."]],
"mute":[],"room":{},"gain":{},"bed":["e8s2",11.0,14.9,-44],"sfx":[["e8s1",6.3,8.95,1],["e8s2",4.2,6.2,1],["e8box2",.45,2.7,1.5]]}
if os.path.exists('e8s5.mp4'):
    c["cuts"].append(["e8s5v",.1,9.6]);c["vo"]+=json.load(open('e8s5vo.json'))
json.dump(c,open('ep8.json','w'),ensure_ascii=False)
