dogumgunleri = []

def kisi_ekle():
    isim = input("İsim: ")
    tarih = input("Doğum tarihi (GG-AA-YYYY): ")

    dogumgunleri.append({
        "isim": isim,
        "tarih": tarih
    })

    print("Kayıt eklendi!")

def tumunu_listele():
    if not dogumgunleri:
        print("Kayıt yok!")
        return

    print("\n--- Tüm Doğum Günleri ---")
    for kisi in dogumgunleri:
        print(f"{kisi['isim']} - {kisi['tarih']}")

def ay_sorgula():
    ay = input("Hangi ay? (01-12): ")

    bulunan = False

    print(f"\n--- {ay}. Ay Doğum Günleri ---")
    for kisi in dogumgunleri:
        if kisi["tarih"].split("-")[1] == ay:
            print(f"{kisi['isim']} - {kisi['tarih']}")
            bulunan = True

    if not bulunan:
        print("Bu ayda doğum günü yok.")

def gun_sorgula():
    gun = input("Hangi gün? (01-31): ")

    bulunan = False

    print(f"\n--- {gun}. Gün Doğum Günleri ---")
    for kisi in dogumgunleri:
        if kisi["tarih"].split("-")[0] == gun:
            print(f"{kisi['isim']} - {kisi['tarih']}")
            bulunan = True

    if not bulunan:
        print("Bu günde doğum günü yok.")


while True:
    print("\n=== DOĞUM GÜNÜ HATIRLATICI ===")
    print("1- Kişi Ekle")
    print("2- Tümünü Listele")
    print("3- Aya Göre Sorgula")
    print("4- Güne Göre Sorgula")
    print("5- Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        kisi_ekle()

    elif secim == "2":
        tumunu_listele()

    elif secim == "3":
        ay_sorgula()

    elif secim == "4":
        gun_sorgula()

    elif secim == "5":
        print("Çıkış yapılıyor...")
        break

    else:
        print("Geçersiz seçim!")