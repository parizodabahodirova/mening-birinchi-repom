harorat = float(input("Haroratni kiriting: "))
birlik = input("Birlikni tanlang (C yoki F): ")

if birlik == "C":
    F = (harorat * 9/5) + 32
    print("Farengeytda:", F)

elif birlik == "F":
    C = (harorat - 32) * 5/9
    print("Selsiyda:", C)

else:
    print("Noto'g'ri birlik kiritildi!")
