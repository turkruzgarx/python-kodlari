import random

print("=== KOD-ASİSTAN: SAYI TAHMİN OYUNU MODÜLÜ AKTİF ===")
print("sistem 1 ile 50 arasında gizli bir sayı belirledi. bulmak için 5 hakkınız var!\n")

gizli_sayi = random.randint(1, 50)
kalan_hak = 5
tahmin_sayaci = 0

while kalan_hak > 0:
    girdi = input(f"kalan hakkınız ({kalan_hak}) - tahmininizi giriniz: ").strip()
    tahmin =  int(girdi)

    if tahmin < 1 or tahmin > 50:
        print("uyarı: tahmininiz 1 ile 50 arasında olmalıdır.")
        print("sistem kararlığını korumak için bu adım atlanıyor ve hakkınız eksilmiyor.\n")

        continue

    tahmin_sayaci += 1
    kalan_hak -= 1

    if tahmin == gizli_sayi:
        print(f"\ntebrikler! gizli sayıyı {tahmin_sayaci} denemenizde buldunuz.")

        break
    elif tahmin > gizli_sayi:
        print("ipucu: Daha KÜÇÜK bir sayı girmelisiniz.\n")
    else:
        print("ipucu: Daha BÜYÜK bir sayı girmelisiniz.\n")

if kalan_hak == 0 and tahmin != gizli_sayi:
    print("\nMaalesef hakkınız bitti ve oyun sonlandı.")
    print(f"sistemin belirlediği gizli sayı: {gizli_sayi} idi. bir sonraki sefere başarılar!")

    print("\n=== OYUN MODÜLÜ KAPATILDI ===")