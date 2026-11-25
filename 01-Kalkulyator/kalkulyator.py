# 1-Mavzu: "Kalkulyator" loyihasi
# Kiritish, arifmetik amallar va Decision (if-elif-else) zanjiri

print("=== Oddiy Kalkulyator ===")

# 1. Kiritish (Input) qismi
son1 = float(input("Birinchi sonni kiriting: "))
amal = input("Amalni tanlang (+, -, *, /): ")
son2 = float(input("Ikkinchi sonni kiriting: "))

# 2. Decision zanjiri va arifmetik amallar
if amal == "+":
    natija = son1 + son2
    print(f"Natija: {son1} + {son2} = {natija}")

elif amal == "-":
    natija = son1 - son2
    print(f"Natija: {son1} - {son2} = {natija}")

elif amal == "*":
    natija = son1 * son2
    print(f"Natija: {son1} * {son2} = {natija}")

elif amal == "/":
    # Nolga bo'lishni tekshirish
    if son2 != 0:
        natija = son1 / son2
        print(f"Natija: {son1} / {son2} = {natija}")
    else:
        print("Xatolik: Sonni nolga bo'lish mumkin emas!")

else:
    print("Xatolik: Noto'g'ri arifmetik amal kiritildi!")
