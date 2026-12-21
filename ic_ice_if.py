sistem_parolasi = "Fatih1453"
dogrulama_kodu = 5532

girilen_parola = input("sistem parolasını giriniz: ")

if girilen_parola == sistem_parolasi:
    print("1. aşama başarılı: parola doğrulandı.")
    girilen_kod = int(input("telefonunuza gelen 4 haneli doğrulama kodunu giriniz: "))
    if girilen_kod == dogrulama_kodu:
        print("2. Aşama başarılı: kimlik doğrulandı.giriş yapıldı.")
    else:
        print("doğrulama kodu hatalı. 2. aşama kod hatası! erişim engellendi.")
else:
    print("erişim engellendi: hatalı sistem parolası!")