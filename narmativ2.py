oquvchilar = ["Ali", "Vali", "Laylo", "Mavluda"]
reytinglar = {
    "Ali" : (5, 4, 3),
    "Vali" : (4, 4, 5),
    "Laylo" : (5, 5, 5),
    "Mavluda" : (3, 4, 3)
}
tugilgan_kunlar = {
    "Ali" : "2005-05-01",
    "Vali" : "2004-08-15",
    "Laylo" : "2005-09-12",
    "Mavluda" : "2004-12-25"
}

yangi_oquvchi = str(input("Yangi o'quvchi ismini kiriting:"))
tugilgan_kuni = input(f"{yangi_oquvchi}ning tug'ilgan kunini kiriting (YYYY-MM-DD)")
oquvchilar.append(yangi_oquvchi)
tugilgan_kunlar[yangi_oquvchi] = tugilgan_kuni
reytinglar[yangi_oquvchi] = (0, 0, 0)
print(f"Yangi o'quvchi ro'yxatga qoshildi.")




ochirish = input("O'chiriladigan o'quvchini ismini kiriting:")
if ochirish in oquvchilar:
    oquvchilar.remove(ochirish)
    del tugilgan_kunlar[ochirish]
    del reytinglar[ochirish]
    print(f"{ochirish} royxatdan o'chirildi")
else:
    print(f"{ochirish} royxatda mavjud emas")



print("O'quvchilar va ularning reytinglari")
for oquvchi in oquvchilar:
    reyting = reytinglar[oquvchi]
    print(f"{oquvchi} : {reyting}")
    if reyting == (5, 5, 5):
        print(f"{oquvchi} reytingi a'lo! Tabriklaymiz!")
    elif all (baho >= 4 for baho in reyting):
        print(f"{oquvchi} reytingi yaxshi!")

print("O'quvchilarning tug'ilgan kunlari:")
for oquvchi, tugilgan_kuni in tugilgan_kunlar.items():
    print(f"{oquvchi} : {tugilgan_kuni}")


qatnashuvchilar = set()
qatnashuvchi = input("Darsga qatnashayotgan o'quvchini kiriting:")
qatnashuvchilar.add(qatnashuvchi)
print(f"{qatnashuvchi} qatnashuvchilar ro'yxatiga qo'shildi")



kelmagan_oquvchi = input("Darsga kelmagan o'quvchi ismini kiriting:")
if kelmagan_oquvchi in qatnashuvchilar:
    qatnashuvchilar.remove(kelmagan_oquvchi)
    print(f"{kelmagan_oquvchi} qatnashuvchilar royxatidan o'chirildi.")
else:
    print(f"{kelmagan_oquvchi} qatnashuvchilar royxatida mavjud emas.")


print("Darsga qatnashayotgan o'quvchilar:")
print(qatnashuvchilar)
