import json,os
# i3end = new Azlan & Eza ending in this series' cafe (user asked for a new background)
ENDIN,ENDOUT=0,7.0
# Ep 3 "Untuk Iman": (clip, in, out, sound of the place, dip to dark before). Clips s5-s9 are filled in as they arrive.
X=[('i3s1',.05,4.3,'nite'),('i3s1',4.45,10.3,'nite'),('i3s5r',3.52,6.36,'nite'),
('i3s2r',.05,3.3,'day',.6),('i3s2r',3.45,8.05,'day'),
('i3s3r',.05,4.4,'day',.6),('i3s3r',4.52,9.35,'day'),('i3door',.3,6.8,'day'),('i3s3r',9.5,14.2,'day'),
('i3book',0,6.6,'day'),('i3s6r',.05,3.45,'day'),
# 18 years in five memories (Ep 1-2); the room tone stays the same so the sound never comes and goes
('i1s5a',.4,3.6,'day'),('i1s9',.2,3.1,'day'),('i1s8b',8.6,12.0,'day'),('i2s7b',.2,3.8,'day'),('i2s10r',.1,3.3,'day'),('i3gold',.1,5.8,'day'),
('i3s4',.05,4.6,'day'),('i3s5r',.05,3.4,'day'),('i2s3r',9.62,12.9,'day'),('i3s4',9.65,14.6,'day'),
('i3s5r',6.5,12.8,'park',.6),('i3spend',.2,9.4,'day',.6),
('i3s7r',.05,4.3,'park',.6),('i3s6r',3.55,6.6,'park'),('i3s6r',7.9,12.9,'park'),('i3s9r',.05,7.36,'park'),('i3s9r',7.5,12.9,'park'),
('i3s7r',4.45,10.5,'day',.6),('i3box40',.1,4.8,'day'),('i3s7r',10.65,14.05,'day'),
('i3s8r',.05,3.48,'caf',.6),('i3s8r',3.6,9.72,'caf'),('i3s8r',9.85,13.4,'caf'),('i3end',ENDIN,ENDOUT,'caf',.6)]
if not os.path.exists('i3end.mp4'):X=[x for x in X if x[0]!='i3end']
SRC={'sea':('i1s1b',5.6,11.6,-40),'park':('g3s4',5.0,10.4,-42),'day':('g3s4',5.0,10.4,-45),'nite':('g1s3',7.2,12.2,-45),'caf':('i1s8',.2,4.6,-43)}
V=[["i3s1",6.05,"s_iman_3a",0,9,"Kalau Iman dapat / masuk universiti, / kita mampu ke, mama?"],
["i3s2r",3.7,"s_iman_3b",0,1.8,"Iman buat pinjaman je."],["i3s2r",5.8,"s_iman_3b",1.9,9,"Tak nak susahkan / ayah dengan mama."],
["i3s3r",5.65,"s_haziq_3a",0,9,"Iman dah tinggi macam mama. / Ayah dah janji nak cerita."],
["i3s6r",.25,"s_haziq_3b",0,9,"Satu gram sebulan. / Sejak Iman lahir."],["i3s6r",9.05,"s_haziq_3d",0,9,"Tahniah, Iman. / Tak ada satu pun hutang belajar."],
["i3s4",2.25,"s_iman_3c",0,9,"Sebab ni kita tak pergi Jepun?"],["i3s5r",.5,"s_nadia_3a",0,9,"Kita pergi pantai. / Iman seronok tak?"],
["i3s5r",7.78,"s_nadia_3b",0,1.24,"Belajar betul-betul."],["i3s5r",9.43,"s_nadia_3b",1.25,9,"Yang lain, ayah dan mama / dah sediakan."],
["i3s4",12.35,"s_iman_3d",0,9,"Seronok sangat."],
["i3spend",1.6,"s_haziq_3c",0,2.1,"Setiap tahun, empat puluh gram."],["i3spend",6.9,"s_haziq_3c",2.2,9,"Emas itu dah buat kerjanya."],
["i3s9r",.8,"s_iman_3f",0,9,"Terima kasih, ayah, mama. / Banyak yang / ayah dan mama korbankan, / demi pelajaran Iman."],
["i3s7r",5.15,"s_nadia_3c",0,1.13,"Ni lebihannya."],["i3s7r",6.83,"s_nadia_3c",1.13,2.42,"Empat puluh gram."],["i3s7r",8.43,"s_nadia_3c",2.45,9,"Modal permulaan Iman."],
["i3s8r",3.65,"s_iman_3e",0,1.85,"Gaji pertama Iman / dah masuk."],["i3s8r",5.5,"s_iman_3e",1.85,3.45,"Iman dah simpan dulu."],["i3s8r",7.1,"s_iman_3e",3.45,9,"Yang ni, / reward untuk ayah dan mama."]]
END=[["i3end",.83,"s_azlan_3a",0,9,"Nak simpan emas?"],["i3end",2.6,"s_eza_3a",0,9,"Hubungi kami hari ini."]]
if os.path.exists('i3end.mp4'):V+=END
beds=[];i=0
while i<len(X):
    j=i
    while j+1<len(X) and SRC[X[j+1][3]]==SRC[X[i][3]]:j+=1
    c,a,b,d=SRC[X[i][3]];beds.append([i,j,c,a,b,d]);i=j+1
MEM={'i1s5a','i1s9','i1s8b','i2s7b','i2s10r','i2s3r'}
DIS={str(k):.5 for k in range(1,len(X)) if X[k][0] in MEM or X[k-1][0] in MEM}
C={"title":"Untuk Iman","sub":"Episod 3: Untuk Iman","card":0,"cuts":[list(x[:3]) for x in X],"vo":V,"room":{},"gain":{},"dip":{str(k):x[4] for k,x in enumerate(X) if len(x)>4},"dissolve":DIS,"beds":beds,"mute":[[c,-1,30] for c in {x[0] for x in X}]}
json.dump(C,open('ep3.json','w'),ensure_ascii=False)
miss=sorted({x[0] for x in X if not os.path.exists(x[0]+'.mp4')});print('belum ada:',miss,len(X),round(sum(x[2]-x[1] for x in X),1))
t=0
for x in X:
    for v in V:
        if v[0]==x[0] and x[1]<=v[1]<x[2]:print(round(t+v[1]-x[1],1),v[2],v[5])
    t+=x[2]-x[1]
