print("------KULLANICIANALİZRAPORU------")

isim = input("İsim: ")
soyisim = input("Soyisim: ")
yas = int(input("Yaş: "))

teknolojiler = []
teknoloji1 = input("1. Teknoloji: ")
teknoloji2 = input("2. Teknoloji: ")
teknoloji3 = input("3. Teknoloji: ")

teknolojiler.append(teknoloji1)
teknolojiler.append(teknoloji2)
teknolojiler.append(teknoloji3)

tam_isim = isim + " " + soyisim
print("İsim & Soyisim: ", tam_isim.upper())
print("İsim karakter sayısı: ", len(isim))

print("Sevdiğim Teknolojiler: ")
print(teknolojiler)
if yas > 18:
    print("Yazılım yolculuğuna hazırsın!")
else:
    print("Erken başladın bu çok iyi.")

if len(teknolojiler) == 3:
    print("Keşfetmeye açıksın.")
else:
    print("Listeyi genişletebilirsin.")

print("-----------------------------------")
