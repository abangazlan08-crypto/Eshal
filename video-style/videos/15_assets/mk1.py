import json,os,sys
X=[('i1s1',0,4.2,'caf'),('i1s1h',4.3,8.2,'caf'),('i1s1n',9.4,14.2,'caf'),('i1s1b',0,4.35,'sea'),('i1s1b',4.5,8.2,'mall'),('i1s1b',8.3,11.9,'mall'),
('i1s2r',0,4.3,'day'),('i1s2r',4.45,8.0,'nite'),('i1s2r',8.15,13.6,'nite'),('i1s3',0,4.55,'day',.6),('i1s3',5.65,9.9,'day'),('h1',0,4.5,'day',.6),('h1',4.65,8,'day'),
('i1s4r',0,3.0,'day',.6),('i1s4r',3.08,6.0,'day'),('i1s4r',6.1,9.1,'day'),('i1s4r',10.2,14.55,'day')]
X+=[('i1s4c',.05,4.5,'day',.6),('i1s4c',4.65,8.45,'day'),('i1s4c',8.65,13.9,'hosp',.6)]
X+=[('i1s5a',0,4.6,'hosp',.6),('i1s5r',4.85,8.75,'hosp'),('i1s5r',11.6,13.95,'hosp'),('i1s6b',0,3.8,'nite',.6),('i1s6b',3.95,8.8,'nite'),('i1s6b',10.0,13.7,'nite'),
('i1s8r',0,4.65,'cafd',.6),('i1s7e',0,5.3,'cafd'),('i1s7a',6.9,12.85,'cafd'),('i1s8r',4.8,8.87,'cafd'),('i1s8r',9.0,12.8,'cafd'),
('i1s8b',0,3.95,'day',.6),('i1s8b',5.95,8.3,'day'),
('i1s8c',0,4.6,'day',.6),('i1s8c',4.8,9.45,'day'),('i1s8c',9.65,14.9,'day'),
('i1s8b',8.45,14.6,'park',.6),('i1s9',0,3.3,'day',.6),('i1door',0,5.4,'day'),('i1s9r',6.72,10.2,'day'),('i1s9r',10.3,13.7,'day')]
SRC={'caf':('i1s8',.2,4.6,-43),'cafd':('i1s8',.2,4.6,-43),'sea':('i1s1b',5.6,11.6,-40),'park':('g3s4',5.0,10.4,-42),'mall':('i1s8',.2,4.6,-43),'day':('g3s4',5.0,10.4,-45),'nite':('g1s3',7.2,12.2,-45),'hosp':('g1s3',7.2,12.2,-45)}
beds=[];i=0
while i<len(X):
    j=i
    while j+1<len(X) and SRC[X[j+1][3]]==SRC[X[i][3]]:j+=1
    c,a,b,d=SRC[X[i][3]];beds.append([i,j,c,a,b,d]);i=j+1
V=[["i1s1h",5.15,"s_haziq_1a",0,9,"Gaji masuk! / Jom, reward diri."],["i1s1n",11.37,"s_nadia_1a",0,9,"Kerja penat-penat, / mestilah enjoy."],
["i1s2r",9.1,"s_haziq_1b",0,1.05,"Tinggal ni je?"],["i1s2r",11.2,"s_haziq_1b",1.2,9,"Takpe, / bulan depan baru simpan."],
["i1s4r",.1,"s_nadia_1b",0,9,"Abang... / kita nak jadi tiga orang."],["i1s4r",7.0,"s_nadia_1c",0,9,"Simpanan kita ada berapa, bang?"],["i1s4r",13.3,"s_haziq_1c",0,9,"Tak ada."],
["i1s5r",5.4,"s_haziq_1d",0,1.27,"Assalamualaikum, Iman."],["i1s5r",7.28,"s_haziq_1d",1.30,9,"Ini ayah."],
["i1s6b",4.3,"s_haziq_1e",0,9,"Setiap bulan saya reward diri. / Untuk dia, satu apa pun tak ada."],["i1s6b",10.4,"s_nadia_1d",0,1.78,"Mulai bulan ni, Iman dulu."],["i1s6b",12.56,"s_nadia_1d",1.79,9,"Kita kemudian."],
["i1s7e",.1,"s_eza_1a",0,9,"Sediakan tunai kecemasan dulu, / Puan Nadia. / Lepas tu, baru simpan untuk Iman."],["i1s7a",7.4,"s_azlan_1a",0,9,"Sasarkan dua ratus gram. / Encik Haziq ada lapan belas tahun. / Satu gram sebulan."],
["i1s8r",5.15,"s_azlan_1b",0,9,"Emas ada naik, ada turun. / Yang penting, jangan berhenti."],["i1s9r",6.74,"s_nadia_1e",0,9,"Satu gram, Iman. / Lagi seratus sembilan puluh sembilan."]]
C={"title":"Untuk Iman","sub":"Episod 1: Reward Diri","next":"Episod 2: Kemudian","cuts":[list(x[:3]) for x in X],"vo":V,"room":{},"gain":{},"dip":{str(k):x[4] for k,x in enumerate(X) if len(x)>4},"dissolve":{"3":.5,"6":.5,"7":.8},"beds":beds,"mute":[[c,-1,30] for c in {x[0] for x in X}]}
json.dump(C,open('ep1.json','w'),ensure_ascii=False);print(len(X),round(sum(x[2]-x[1] for x in X),1),beds)
