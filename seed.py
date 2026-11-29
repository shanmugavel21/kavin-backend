# brand,model,ram,storage,mrp,offer,stock,tags,display,camera,cpu,battery,cam,bat,perf
ROWS=[
("Samsung","Galaxy S24 FE",8,128,59999,49999,6,"new",'6.7" AMOLED 120Hz',"50MP + 12MP + 8MP","Exynos 2400e","4700 mAh",9,7,8),
("Samsung","Galaxy A35 5G",8,128,30999,26999,12,"best",'6.6" Super AMOLED 120Hz',"50MP OIS + 8MP + 5MP","Exynos 1380","5000 mAh",7,8,6),
("Apple","iPhone 15",6,128,79900,69900,4,"new",'6.1" Super Retina XDR',"48MP + 12MP","A16 Bionic","3349 mAh",10,6,9),
("Apple","iPhone 13",4,128,59900,46999,3,"best",'6.1" Super Retina XDR',"12MP + 12MP","A15 Bionic","3240 mAh",9,6,8),
("Vivo","V30 5G",8,256,37999,33999,8,"new",'6.78" AMOLED 120Hz',"50MP Aura Light + 50MP","Snapdragon 7 Gen 3","5000 mAh",9,8,7),
("Vivo","T3 5G",8,128,21999,18999,15,"best",'6.67" AMOLED 120Hz',"50MP Sony + 2MP","Dimensity 7200","5000 mAh",7,8,7),
("Oppo","Reno12 5G",8,256,40999,36999,5,"new",'6.7" AMOLED 120Hz',"50MP + 50MP + 8MP","Dimensity 7300","5000 mAh",9,8,7),
("Oppo","A3x",4,64,12499,9999,20,"",'6.67" LCD 90Hz',"8MP + 0.08MP","Snapdragon 6s 4G","5100 mAh",4,9,3),
("Redmi","Note 13 Pro 5G",8,256,29999,24999,14,"best",'6.67" AMOLED 120Hz',"200MP OIS + 8MP + 2MP","Snapdragon 7s Gen 2","5100 mAh",9,8,7),
("Redmi","13C 5G",4,128,10999,8999,25,"",'6.74" LCD 90Hz',"50MP + 2MP","Dimensity 6100+","5000 mAh",5,9,4),
("Realme","12 Pro 5G",8,256,31999,25999,7,"new",'6.7" OLED 120Hz',"50MP + 64MP Periscope","Snapdragon 6 Gen 1","5000 mAh",9,8,6),
("Realme","Narzo 70x 5G",4,128,12999,10499,18,"best",'6.72" LCD 120Hz',"50MP + 2MP","Dimensity 6100+","5000 mAh",5,9,4),
("OnePlus","12R",8,128,42999,39999,0,"",'6.78" AMOLED 120Hz',"50MP + 8MP + 2MP","Snapdragon 8 Gen 2","5500 mAh",8,10,10),
("OnePlus","Nord CE4",8,128,26999,23999,9,"new",'6.7" AMOLED 120Hz',"50MP Sony + 8MP","Snapdragon 7 Gen 3","5500 mAh",7,9,7),
("iQOO","Neo 9 Pro",8,256,39999,34999,6,"best",'6.78" AMOLED 144Hz',"50MP OIS + 8MP","Snapdragon 8 Gen 2","5160 mAh",8,9,10),
("iQOO","Z9 5G",8,128,21999,17999,11,"",'6.67" AMOLED 120Hz',"50MP Sony OIS + 2MP","Dimensity 7200","5000 mAh",7,9,7)]
KEYS="brand model ram storage mrp offer stock tags display camera cpu battery cam bat perf".split()
SEED=[dict(zip(KEYS,r),offerText="Free tempered glass",img="") for r in ROWS]
