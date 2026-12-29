import json,os
# i3end = new Azlan & Eza ending in this series' cafe (user asked for a new background)
# Ep 3 "Untuk Iman": (clip, in, out, sound of the place, dip to dark before). Clips s5-s9 are filled in as they arrive.
X=[('i3s1',.05,4.3,'nite'),('i3s1',4.45,10.3,'nite'),('i3s5r',4.1,6.9,'nite'),
('i3s2r',.05,3.3,'day',.6),('i3s2r',3.45,8.05,'day'),
('i3s3r',.05,4.4,'day',.6),('i3s3r',4.52,9.35,'day'),('i3door',.3,6.8,'day'),('i3s3r',9.5,14.2,'day'),
('i3book',0,6.6,'day'),('i3s6r',.05,3.45,'day'),('i3gold',.1,5.8,'day'),
('i3s4',.05,4.6,'day'),('i3s5r',.05,3.95,'day'),('i2s3r',9.62,12.9,'sea'),('i3s4',9.65,14.6,'day'),
('i3s7',0,4.3,'park',.6),('i3s5r',7.1,13.4,'park'),('i3spend',.2,9.3,'day',.6),
('i3s6r',3.55,7.75,'park',.6),('i3s6r',7.9,12.9,'park'),('i3s7',4.5,14.8,'day',.6),('i3box40',.1,4.6,'day'),
('i3s8',.05,14.8,'cafd',.6),('i3end',.1,8.0,'cafd',.6)]
V=[["i3s1",6.05,"s_iman_3a",0,9,"Kalau Iman dapat masuk universiti, / kita mampu ke, mama?"],
["i3s2r",3.7,"s_iman_3b",0,1.8,"Iman buat pinjaman je."],["i3s2r",5.8,"s_iman_3b",1.9,9,"Tak nak susahkan / ayah dengan mama."],
["i3s3r",5.65,"s_haziq_3a",0,9,"Iman dah tinggi macam mama. / Ayah dah janji nak cerita."],
["i3s6r",.25,"s_haziq_3b",0,9,"Satu gram sebulan. / Sejak Iman lahir."],["i3s6r",9.05,"s_haziq_3d",0,9,"Tahniah, Iman. / Tak ada satu pun hutang belajar."],
["i3s4",2.25,"s_iman_3c",0,9,"Sebab ni kita tak pergi Jepun?"],["i3s5r",.5,"s_nadia_3a",0,.86,"Kita pergi pantai."],["i3s5r",1.95,"s_nadia_3a",.86,9,"Iman seronok tak?"],
["i3s5r",8.35,"s_nadia_3b",0,1.24,"Belajar betul-betul."],["i3s5r",10.0,"s_nadia_3b",1.25,9,"Yang lain, ayah dan mama / dah sediakan."],
["i3s4",12.35,"s_iman_3d",0,9,"Seronok sangat."],
["i3spend",1.6,"s_haziq_3c",0,2.1,"Setiap tahun, empat puluh gram."],["i3spend",6.9,"s_haziq_3c",2.2,9,"Emas itu dah buat kerjanya."],
["i3end",1.5,"s_azlan_3a",0,9,"Nak simpan emas?"],["i3end",3.25,"s_eza_3a",0,9,"Hubungi kami hari ini."]]
miss=sorted({x[0] for x in X if not os.path.exists(x[0]+'.mp4')});print('belum ada:',miss,'| jumlah',round(sum(x[2]-x[1] for x in X),1))
