# Bit Maskeleme ile Cihaz Kontrolü
# 8 cihazın açık/kapalı durumu tek bir sayıda (0-255) tutulur.
# Her cihaz bir bite karşılık gelir: listedeki sırası = bit numarası.

# Cihaz listesi: indeks 0 -> bit 0, indeks 1 -> bit 1, ...
CIHAZLAR = ["Güç", "Wi-Fi", "Bluetooth", "Kamera",
            "Mikrofon", "GPS", "Ekran", "Hoparlör"]


# Bu fonksiyon verilen bit numarası için maske üretir.
# 1 << 3 demek 1'i 3 basamak sola kaydır demek: 00000001 -> 00001000
def maske_uret(bit_no):
    return 1 << bit_no


# Bu fonksiyon verilen bitteki cihazı açar (OR ile).
# OR: bit zaten 1 ise 1 kalır, 0 ise 1 olur. Diğer bitler değişmez.
def ac(durum, bit_no):
    return durum | maske_uret(bit_no)


# Bu fonksiyon verilen bitteki cihazı kapatır (AND ve NOT ile).
# ~maske o biti 0, diğer bitleri 1 yapar. AND ile sadece o bit sıfırlanır.
def kapat(durum, bit_no):
    return durum & ~maske_uret(bit_no)


# Bu fonksiyon verilen bitteki cihazı tersine çevirir (XOR ile).
# XOR: 1 ise 0, 0 ise 1 yapar. İki kez yapılırsa eski hâline döner.
def tersle(durum, bit_no):
    return durum ^ maske_uret(bit_no)


# Bu fonksiyon durumu ikilik sayı ve tablo olarak ekrana yazar.
def durumu_goster(durum):
    print()
    print("Durum (ikilik):", format(durum, "08b"))   # 8 haneli ikilik
    print("Durum (onluk) :", durum)
    print("-" * 28)
    for i in range(8):
        # durum & maske sıfırdan farklıysa o bit 1'dir, yani cihaz açıktır
        if durum & maske_uret(i) != 0:
            kutu = "[ ON ]"
        else:
            kutu = "[ OFF]"
        print("Bit", i, "|", CIHAZLAR[i].ljust(10), kutu)
    print("-" * 28)


# Bu fonksiyon kullanıcıya cihaz seçtirir ve bit numarasını döndürür.
# Geçersiz giriş olursa tekrar sorar, program çökmez.
def cihaz_sec():
    for i in range(8):
        print(i, "-", CIHAZLAR[i])
    while True:
        giris = input("Cihaz numarası (0-7): ")
        try:
            numara = int(giris)
        except ValueError:
            print("Hata: Lütfen bir sayı girin.")
            continue
        if 0 <= numara <= 7:
            return numara
        print("Hata: Numara 0 ile 7 arasında olmalı.")


# Bu fonksiyon menüyü ekrana yazar.
def menu_yazdir():
    print()
    print("===== MENÜ =====")
    print("1 - Durumu göster")
    print("2 - Cihaz aç")
    print("3 - Cihaz kapat")
    print("4 - Cihaz tersle")
    print("0 - Çıkış")


# Ana program: menüyü gösterir ve seçime göre işlem yapar.
def main():
    durum = 0   # Başlangıçta tüm cihazlar kapalı: 00000000

    while True:
        menu_yazdir()
        secim = input("Seçiminiz: ")

        if secim == "1":
            durumu_goster(durum)
        elif secim == "2":
            bit = cihaz_sec()
            durum = ac(durum, bit)       # fonksiyon yeni durumu döndürür
            durumu_goster(durum)
        elif secim == "3":
            bit = cihaz_sec()
            durum = kapat(durum, bit)
            durumu_goster(durum)
        elif secim == "4":
            bit = cihaz_sec()
            durum = tersle(durum, bit)
            durumu_goster(durum)
        elif secim == "0":
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim, tekrar deneyin.")


# Dosya doğrudan çalıştırılırsa main() başlar.
# Başka bir dosyadan import edilirse otomatik başlamaz.
if __name__ == "__main__":
    main()