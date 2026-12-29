import json
# Ep 2 "Kemudian": (clip, in, out, sound of the place, dip to dark before)
X=[('i2s1b',.05,4.45,'day'),('i2s1b',4.65,10.3,'day'),('i2s1b',11.1,14.55,'day'),('i2s2r',.8,3.3,'day',.6),('i2s2r',4.5,7.3,'day'),('i2s2r',7.42,11.9,'day'),('i2s2r',12.1,14.7,'day'),
('i2s3r',.05,4.8,'sea',.6),('i2s3r',4.95,9.42,'sea'),('i2s3r',9.62,13.9,'sea'),('i2door',.3,9,'day',.6),
('i2s4r',0,5.35,'day',.6),('i2s4r',5.5,10.72,'day'),('i2s4r',10.88,13.7,'day'),('i2s5r',.05,3.95,'day',.6),('i2s5r',4.12,10.05,'day'),('i2s5r',10.25,12.7,'day'),
('i2s6r',.05,3.3,'nite',.6),('i2s6r',3.45,6.5,'nite'),('i2s6r',6.62,12.0,'nite'),('i2s6r',12.2,13.9,'nite'),
('i2s7b',0,4.5,'rain',.6),('i2s7b',4.65,10.25,'rain'),('i2bookA',0,6.6,'rain'),('i2s7b',10.45,14.9,'rain'),
('i2s9',0,4.8,'park',.6),('i2s9',5.1,9.4,'park'),('i2s9',9.7,14.8,'nite'),
('i2s8t',0,4.3,'day',.6),('i2s8t',4.42,8.05,'day'),('i2bookB',0,4.4,'day'),('i2s8t',8.07,10.1,'day'),('i2s8t',10.22,13.4,'day'),('i2door2',.2,6.6,'day',.6),
('i2s10r',0,3.85,'day',.6),('i2s10r',3.95,6.12,'day'),('i2s10r',6.22,9.95,'day'),('i2s10r',10.1,12.5,'day')]
SRC={'sea':('i1s1b',5.6,11.6,-40),'park':('g3s4',5.0,10.4,-42),'day':('g3s4',5.0,10.4,-45),'nite':('g1s3',7.2,12.2,-45),'rain':('i2s7',7.5,13.5,-37)}
V=[["i2s1b",6.0,"s_haziq_2a",0,9,"Korang pergilah dulu. / Aku dah janji / dengan anak aku."],["i2s2r",5.12,"s_nadia_2a",0,9,"Tak nak tukar telefon, bang?"],
["i2s2r",8.0,"s_haziq_2b",0,1.05,"Boleh guna lagi."],["i2s2r",9.4,"s_haziq_2b",1.08,9,"Reward abang, kemudian."],
["i2s3r",5.75,"s_nadia_2b",0,9,"Kita tetap berjalan. / Cuma simpan dulu, / baru jalan."],
["i2s4r",.4,"s_kecil_2a",0,9,"Mama, kawan Iman / pergi Jepun. / Kita bila?"],["i2s4r",8.32,"s_nadia_2c",0,9,"Kita pergi pantai dulu, ya?"],
["i2s5r",6.6,"s_haziq_2c",0,9,"Syarikat tutup, Nadia."],["i2s6r",4.45,"s_haziq_2d",0,9,"Kita jual emas Iman sikit?"],
["i2s6r",6.9,"s_nadia_2d",0,9,"Jangan, bang. / Tunai kecemasan kita ada. / Memang untuk hari macam ni."],
["i2bookA",3.0,"s_haziq_2e",0,2.4,"Sepuluh bulan, / sepuluh kotak kosong."],["i2s7b",11.3,"s_haziq_2e",2.5,9,"Tapi satu gram pun / kami tak jual."],
["i2s8t",4.5,"s_azlan_2a_tel",0,9,"Tertinggal bukan gagal, / Encik Haziq. / Sambung saja semula."],["i2s8t",8.12,"s_haziq_2f",0,9,"Satu gram, Nadia. / Kita sambung."],
["i2s10r",4.05,"s_kecil_2b",0,9,"Ayah, / nombor ni untuk apa?"],["i2s10r",6.45,"s_haziq_2g",0,9,"Nanti bila Iman / dah tinggi macam mama, / ayah cerita."]]
beds=[];i=0
while i<len(X):
    j=i
    while j+1<len(X) and SRC[X[j+1][3]]==SRC[X[i][3]]:j+=1
    c,a,b,d=SRC[X[i][3]];beds.append([i,j,c,a,b,d]);i=j+1
if __name__=='__main__':
    C={"title":"Untuk Iman","sub":"Episod 2: Kemudian","next":"Episod 3: Untuk Iman","cuts":[list(x[:3]) for x in X],"vo":V,"room":{},"gain":{},"dip":{str(k):x[4] for k,x in enumerate(X) if len(x)>4},"dissolve":{"27":.8},"beds":beds,"mute":[[c,4 if c=='i2s8t' else -1,30] for c in {x[0] for x in X}]}
    json.dump(C,open('ep2.json','w'),ensure_ascii=False);print(len(X),round(sum(x[2]-x[1] for x in X),1))
