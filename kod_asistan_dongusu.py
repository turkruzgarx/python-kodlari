print("=== KOD-ASİSTAN AKTİF ÇALIŞMA ORTAMI BAŞLATILDI ===")

while True:
    print("\n--- ANA MENÜ ---")
    print("1- sepet ve indirim hesaplama katmanı")
    print("2- sistem durum raporunu görüntüle")
    print("3- güvenli çıkış")
    print("---------")

    secim = input("lütfen yapmak istediğiniz işlemi giriniz (1/2/3): ").strip()

    if secim == "1":
        print("\n[MODÜL TETİKLENDİ:sepet hesaplama]")
        tutar = float(input("lütfen sepet tutarını giriniz (TL): "))
        if tutar > 500:
            print(f"%10 indirim uygulandı! Ödenecek tutar: {tutar * 0.90:.2f} TL")
        else:
            print(f"indirim uygulanmadı. Ödenecek tutar: {tutar:.2f} TL")

    elif secim == "2":
        print("\n[MODÜL TETİKLENDİ: örnek sistem durum raporu]")
        print(" mevcut sürüm: Kod-Asistan v0.3 - ")
        print("bellek durumu: RAM Kararlı | çekirdek motor: aktif")
        print("depo entegrasyonu: bulut deposu bağlantısı hazır")

    elif secim == "3":
        print("\n güvenli çıkış protokolu devreye girdi.")
        print("güvenli günler dileriz.")
        break

    else:
        print("\nhatalı seçim! girdiğiniz değer menü standartlarına uymuyor.")
        print(" lütfen yalnızca 1,2 veya 3 değerlerinden birini giriniz")
    print("\n=== PROGRAM BAŞARIYLA KAPATILDI ===")