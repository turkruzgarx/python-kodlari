print("=== KOD-ASİSTAN SİSTEMİNE HOŞ GELDİNİZ ===")
kullanici_adi = input("lütfen adınızı giriniz: ")
print(f"merhaba {kullanici_adi}. giriş başarılı.lütfen yapmak istediğiniz işlemi seçiniz:\n")

print("1-siber güvenlik ve kimlik doğrulama testi")
print("2-kararlı vücut kitle indeksi hesaplayıcı")
print("3-sistem sürüm bilgisi ve çıkış")
secim = input("\nseçiminiz (1/2/3): ")
if secim == "1":
    print("\n[SİBER GÜVENLİK MODULÜ AKTİF]")
    kullanici_turu = input("kullanıcı türünüzü giriniz (Yönetici/Misafir):")
    if kullanici_turu == "yönetici":
        print("tam yetki sağlandı. tüm kaynak kodlar erişime açık.")
    elif kullanici_turu == "misafir":
        print("kısıtlı yetki sağlandı.sadece okuma modundasınız.")
    else:
        print("tanımsız rol! güvenlik protokolü devreye girdi.")

elif secim == "2":
    print("\n[VÜCUT KİTLE İNDEKSİ HESAPLAYICI AKTİF]")
    kilo = float(input("kilonuzu giriniz (kg):"))
    boy= float(input("boyunuzu giriniz (örn: 1.75):"))
    vki = kilo/(boy**2)

    print(f"\nHesaplanan indeks değeriniz:{vki:.2f}")

    if vki < 18.5:
        print("durum: standart değerlerin altındasınız.")
    elif 18.5 <= vki < 25:
        print("durum: tebrikler, standart değerdesiniz.")
    else:
        print("durum: standart değerlerin üzerindesiniz.")
elif secim == "3":
    print(f"\nSistemden çıkılıyor... güvenli günler dileriz {kullanici_adi}.")
    print("mevcut proje deposu: GitHub v0.3 - kararlı sürüm.")
else:
    print("\nHatalı seçim! lütfen menüde belirtilen rakamlardan (1,2 veya 3)birini giriniz.")