sepet_listesi = [100.0, 250.0, 75.0]
print("---yapay zeka sepet yönetim sistemi---")

while True:
    girdi = input("ürün fiyatını giriniz çıkmak için \"ÇIKIŞ\" yazınız: ")
    if girdi == "ÇIKIŞ":
        break
    try:
        fiyat = float(girdi)
        sepet_listesi.append(fiyat)
    except ValueError:
        print("geçersiz giriş. lütfen bir sayı giriniz.")

print(f"sepet toplamı: {sum(sepet_listesi)}")

if girdi.upper() == "ÇIKIŞ":
    print("hesaplama yapılıyor...")
    break


else:
    fiyat = float(girdi)
    sepet_listesi.append(fiyat)
    print(f" ürün eklendi. sepetteki ürün sayısı {len(sepet_listesi)}")

sayac = 0 
while sayac < 3:
    print(f"doğrulanıyor... işlem sırası: {sayac}")
sayac += 1

son_indeks = len(sepet_listesi) - 1
print(f"en son eklenen ürünün fiyatı: {sepet_listesi[son_indeks]} TL")