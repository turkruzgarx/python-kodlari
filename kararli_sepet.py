sepet_tutari = float(input("lütfen mevcut sepet tutarını giriniz (TL): "))
kullanici_yasi = int(input("lütfen yaşınızı giriniz:"))

kupon_kod_aktif_mi = True

indirim_onaylandi_mi = kupon_kod_aktif_mi and (kullanici_yasi >= 18 or sepet_tutari > 500)
print("\n---mantıksal analiz sonucu---")
print(f"kupon durumu: {kupon_kod_aktif_mi}")
print(f"birleşik şart sağlandımı?:{indirim_onaylandi_mi}")
print("-----------------------")

if indirim_onaylandi_mi:
    indirim_miktari = sepet_tutari * 0.10
    odenecek_tutar = sepet_tutari - indirim_miktari
    print(f"tebrikler! kampanya şartlarını sağladınız.")
    print(f"uygulanan indirim: {indirim_miktari:.2f}TL")
    print(f"net ödenecek tutar: {odenecek_tutar:.2f}TL")
else:
    print(f"maalesef kampanya şartları sağlanamadı.")
    print(f"net ödenecek tutar:{sepet_tutari:.2f}TL")