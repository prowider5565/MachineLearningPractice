a = 11
# print(a)

# for i in range(10):
#     if i == 5:
#         print("Besh raqami qatnashdi")
#     else:
#         # Keyingi dasturchi mana yozsin
#         pass
#     print("Siklni oxiriga keldi")
# 2753817359

# matn = "9235023"
# r = [3,4,5,6,73,4,5,67]

# a = 147298347

# for i in a:
# while :
#     print("Matn")
#     a += 1



# matn = "salom"
# i = 0
# while True:
#     if len(matn) == i:
#         break
#     print(matn)
#     i += 1


# i = 1
# while True:
#     if i > 100:
#         break
#     print(i)
#     i += 1

# i = 1
# while True:
#     if i > 100:
#         break
    
#     if i % 2 == 1:
#         print(i)
#     i += 1




# mevalar = []
# while True:
#     if len(mevalar) == 10:
#         break
#     meva = input("meva kiriting: ")
#     if meva in mevalar:
#         pass
#     else:
#         mevalar.append(meva)

# print(mevalar)

# 575717
# tursunova zarifa
# 500250004




# gradus = [10,4,56,-9,-45,16,60,34,28,15]
# i = 0
# while True:
#     if len(gradus) == i:
#         break
#     if gradus[i] < 0 and gradus[i] > -10:
#         print("sovuq")
#     elif gradus[i] < -9 and gradus[i] > -50:
#         print("anamal sovuq")
#     elif gradus[i] > 0 and gradus[i] < 16:
#         print("iliq")
#     elif gradus[i] > 15 and gradus[i] < 30:
#         print("havo issiq")
#     elif gradus[i] > 29 and gradus[i] < 70:
#         print("anamal issiq")
#     else:
#         pass
#     i += 1


# foydalanuvchi 15 honalik parolni inputdan kiritmaguncha parolni qayta sorasin

# while True:
#     parol = input("parol kiriting: ")
#     if len(parol) > 14:
#         print("salom")
#         break


# Foydalanuvchi nechta matn va nechta raqam kiritganini chiqarib bersin va 
# siklni necha marta aylanishini ham sorasin.
i = 0
iteration = int(input("sikl necha marta aylansin? ")) # 5
raqam = 0
harf = 0
while iteration != i:
    matn = input("Matnni kiriting: ")
    if len(matn) != 1:
        print("Uzunligi bir bolishi shart")
        continue
    if matn.isalpha():
        harf += 1
    elif matn.isdigit():
        raqam += 1
    i += 1


print("Raqamlar soni: ", raqam)
print("Harflar soni: ", harf)
