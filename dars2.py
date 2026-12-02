sana = int(input("Tug'ilgan sanangiz qachon? "))
yil = int(input("Tug'ilgan yilingiz qachon? "))
print("Salom,", sana, "-sanada,", yil, "-yilda tug'ilganman.")

son1 = int(input("Birinchi sonni kiriting: "))
son2 = int(input("Ikkinchi sonni kiriting: "))
print("Natija:", son1 + son2)

son1 = int(input("Birinchi sonni kiriting: "))
son2 = int(input("Ikkinchi sonni kiriting: "))
print("Yig'indisi:", son1 + son2)
print("Ayirmasi:", son1 - son2)
print("Ko'paytmasi:", son1 * son2)
print("Bo'linmasi:", son1 / son2)

mahsulot_nomi = input("Mahsulot nomini kiriting: ")
mahsulot_narxi = int(input("Mahsulot narxini kiriting: "))
mahsulot_soni = int(input("Mahsulot sonini kiriting: "))
print(mahsulot_nomi, "jami narxi:", mahsulot_narxi * mahsulot_soni)

yosh = int(input("Yoshingiz nechida? "))

if yosh >= 18:
    print("Siz haydovchilik guvohnomasini olishingiz mumkin")
else:
    print("Hali yoshingiz to'lmagan")

harorat = int(input("Bugun havo harorati necha gradus? "))

if harorat > 30:
    print("Havo juda issiq, ko'proq suv iching")
elif harorat >= 15:
    print("Havo iliq, sayr qilish uchun zo'r vaqt!")
else:
    print("Havo sovuq, issiqroq kiyining")
