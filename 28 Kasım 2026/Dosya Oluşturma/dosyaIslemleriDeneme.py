# 5 tane deneme txt dosyası oluşturur.
def cokluDosyaOlustur():
    for i in range(5):
        open(f"28 Kasım 2026/Dosya Oluşturma/Deneme{i}.txt","w")

def pythonDosyasiOlustur():
    open(f"28 Kasım 2026/Dosya Oluşturma/PythonDeneme.py","w")

def dosyayaBilgiYazma():
    open("28 Kasım 2026/Dosya Oluşturma/Rehber.dat", "w",encoding="utf8").write("Erdinç Dönmez 5075466654")

def dosyayaBilgiYazmaGuncelleme():
    dosya = open("28 Kasım 2026/Dosya Oluşturma/Rehber.dat","w",encoding="utf8") # w modu önceden var olan dosyayı siler, yoksa yeni oluşturur, varsa var olan dosyayı siler ve yeniden oluşturur.
    dosya.write("Erdinç Dönmez Yeni\n")

    dosya = open("28 Kasım 2026/Dosya Oluşturma/Rehber.dat","a",encoding="utf8") # a modu önceden var olan dosyayı tutar yoksa yeni oluşturur.                                                                 
    dosya.write("Erdinç Dönmez Yeni2\n")

def dosyayaKlavyedenGirilenBilgiEkleme():
    dosya = open("28 Kasım 2026/Dosya Oluşturma/Rehber.dat","a",encoding="utf8")
    ad = input("Kaydedilecek ad: ")
    nu = input("Kaydedilecek numara: ")
    dosya.write(f"{ad};{nu}\n")

def dosyadanBilgiOkuma():
    d = open("28 Kasım 2026/Dosya Oluşturma/Rehber.dat","r",encoding="utf8")
    #okunan = d.read()   # read ile dosyanın içindeki herşeyi okuyabiliriz.
    okunan = d.readlines()  # readline ile tüm lineları tek tek alır
    print(okunan)

    print("Adı Soyadı: \tTelefonu:")
    print("=========================")
    for kayit in okunan:
        temizKayit = kayit.strip()
        parcaliSekli = temizKayit.split(";")
        print(parcaliSekli[0], "\t", parcaliSekli[1])



dosyadanBilgiOkuma()