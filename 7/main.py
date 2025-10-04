son1=input("son 1 ni yozing:" )
son2=input("son 2 ni yozing:" )
if son1>0 and son2>0:
    print("True")
else son1<0 and son2<0:
    print("False")
yosh=input("Siz necha yoshda siz?:   ")
if yosh>=18:
    print("Siz balog'at yoshiga yetgansiz")
elif yosh<=18:
    print("Uka hali yosh san")
else:
    print("Tur yoqol by: Terminal")
if son1>son2:
    print(f"{son1}>{son2}")
elif son1<son2:
    print(f"{son2}>{son1}")
parol=input("parolni kiriting: ")
if parol==54321:
    print("tizimga xush kelibsiz")
else :
    print("parol notog'ri yoqolib ketin")