# Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler
## Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

| | |
|---|---|
| **Ad Soyad** | Muhammed Fatih Şahin |
| **Öğrenci No** | 26360859057 |
| **Ders** | BLM101 Bilgisayar Mühendisliğine Giriş |
| **Proje** | 3. Proje |

## Proje Hakkında
Projenin ana amacı, enum ya da dizi gibi bellekte fazla yer tutan yapılar kullanmak yerine, bilgisayar mimarisinin temeli olan 1 ve 0’larla verilerin ikili (binary) olarak tutulabileceğini göstermektir. 
Günlük hayatta 1’in açık, 0’ın kapalı anlamına gelmesi gibi, bu mantık bilgisayara uyarlanmıştır: 8 cihazın durumu tek bir baytta saklanır. Bunun temel sebebi belleğin nasıl çalıştığını anlamak ve bellek kullanımında tasarruflu yazılımlar geliştirebilmektir.

## Kurulum ve Çalıştırma
**Gereksinim:** Python 3.x [kendi bilgisayarındaki sürümü yaz: terminalde `python --version`]

Ek kütüphane gerekmez.

```bash
git clone https://github.com/muhamedsahin/BLM101_26360859057_MuhammedFatihSahin.git
cd BLM101_26360859057_MuhammedFatihSahin
python src/bit_maskeleme.py
```

## Menü
| Seçenek | İşlem | Kullanılan operatör |
|---|---|---|
| 1 | Durumu göster | `&` |
| 2 | Cihaz aç | `\|` |
| 3 | Cihaz kapat | `&` ve `~` |
| 4 | Cihaz tersle | `^` |
| 0 | Çıkış | - |

## Cihaz ve Bit Eşleşmesi
| Bit | Cihaz |
|---|---|
| 0 | Güç |
| 1 | Wi-Fi |
| 2 | Bluetooth |
| 3 | Kamera |
| 4 | Mikrofon |
| 5 | GPS |
| 6 | Ekran |
| 7 | Hoparlör |

## Algoritma ve Mimari
### Maske üretimi

1 << 0 = 00000001   (bit 0)
1 << 1 = 00000010   (bit 1)
1 << 3 = 00001000   (bit 3, Kamera)
1 << 7 = 10000000   (bit 7, Hoparlör)

<< operatörü (sola kaydırma) ile bit maskesi oluştururuz. Amacımız, sadece istediğimiz bitin 1 olduğu bir bit deseni elde etmektir. 
1 << n, 00000001 sayısındaki 1'i n basamak sola kaydırır; sağdan boşalan yerlere 0 gelir. 
Böylece sadece n. biti 1 olan bir maske oluşur. Örneğin 1 << 3 = 00001000.

### Açma (OR)
izin   = 00000001     (sadece okuma açık)
maske  = 00000100     (1 << 2, çalıştırma biti)
izin | maske = 00000101     (okuma + çalıştırma açık)

"OR" kapısı için kurallar şu şekildedir
   1 OR 1 = 1 VEYA 1 OR 0 = 1
   0 OR 1 = 1 VEYA 0 OR 0 = 0

OR işlemi bir biti açmak (1 yapmak) için kullanılır.
Kurallar: 1 OR 1 = 1, 1 OR 0 = 1, 0 OR 1 = 1, 0 OR 0 = 0.
Yani iki bitten biri bile 1 ise sonuç 1 olur.
Maskede sadece açmak istediğimiz bit 1'dir; diğer bitler 0 olduğu için x OR 0 = x kuralıyla oldukları gibi kalır.
Cihaz zaten açıksa (1 OR 1 = 1) durum değişmez, yani aynı cihazı tekrar açmak sorun çıkarmaz. 
Bu mantık projede ac(durum, bit_no) fonksiyonunda durum | maske_uret(bit_no) olarak kullanılır.

### Kapatma (AND + NOT)
izin   = 00000111     (okuma, yazma, çalıştırma açık)
maske  = 00000010     (1 << 1, yazma biti)
~maske = 11111101     (yazma biti 0, diğerleri 1)
izin & ~maske = 00000101     (yazma kapandı, diğerleri aynı)

NOT kapısı her şeyin tersini alır mesela 1 yazarsak tersi 0 olur aynı şey 0 içinde geçerli 
AND kapısı ise 0 olduğu gibi 0 döner yani bir bakımdan OR kapısının tersi gibidir OR kapısı
1 olunca mutlaka 1 dönüyor AND kapısı 0 olunca mutlaka 0 dönüyor. Maske için biz mecbur 1 leri
kaydırdığımız için NOT kapısı ile maskenin tersini almak zorundayız.


### Tersleme (XOR)

izin   = 00000101     (okuma ve çalıştırma açık, yazma kapalı)
maske  = 00000010     (1 << 1, yazma biti)
izin ^ maske  = 00000111     (yazma açıldı)

izin   = 00000111
maske  = 00000010
izin ^ maske = 00000101     (aynı maskeyle tekrar: eski hâle döndü)

XOR kapısı ise Farklılarsa 1 Aynılarsa 0 döndüren bir kapıdır yani mesela sadece 1 gönderiyoruz
ilk başta cihaz açılır farklı oldukları için açıldığında cihazda 1 bizim gönderdiğimiz değerde 1
olur bir daha tıkladığımızda 0 olur çünkü aynı oldukları için 0 olacaktır state değeri.
       
### Bit kontrolü

izin   = 00000101     (okuma ve çalıştırma açık)
maske  = 00000100     (1 << 2, çalıştırma biti)
izin & maske = 00000100     (sıfırdan farklı: çalıştırma açık)

izin   = 00000001     (sadece okuma açık)
maske  = 00000100
izin & maske = 00000000     (sıfır: çalıştırma kapalı)

Bu işlem, bir dosyada çalıştırma izninin açık olup olmadığını izni değiştirmeden öğrenmemizi sağlar.
Önce çalıştırma bitinin maskesi üretilir (1 << 2 = 00000100), sonra izin & maske hesaplanır. 
Maskede sadece çalıştırma biti 1 olduğu için, x AND 0 = 0 kuralıyla diğer tüm bitler sıfırlanır ve geriye yalnızca o bit kalır.
İzin açıksa sonuç sıfırdan farklıdır (00000101 & 00000100 = 00000100), kapalıysa sıfırdır (00000001 & 00000100 = 00000000).
Sonuç her zaman 1 çıkmayabileceği için kontrol != 0 ile yapılır.

### Program akışı

program genel olarak bir kumanda gibi çalışmakta küçük bir menü tasarladık kullanıcıdan veri okuyoruz.
projenin ana amacı olan bit maskelemesini olabildiğince sade ve anlaşılır bir şekilde koda döktük.
mainde proje genel hatlarıyla çalışıyor sonrasında diğer yardımcı fonksiyonlar ile kullanıcının talep 
ettiği mantıksal işlemler yapılıyor.

## Dosya Yapısı
```
BLM101_26360859057_MuhammedFatihSahin/
├── src/
│   └── bit_maskeleme.py   # Program kodu
├── sunum.pdf              # Proje sunumu
└── README.md
```

## Kaynakça ve Yapay Zekâ Kullanımı

Bu README belgesinin genel tasarımı için Claude kullanılmıştır. Belge yapay zeka tarafından taslak olarak tasarlanmış olup
içi tamamen "Muhammed Fatih Şahin" tarafında doldurulmuştur. Yazıların tamamı başlıklar hariç bana aittir. Sadece bazı
yazım hatalarının düzeltilmesi için Claude kullanılmıştır. Bunların dışında kod tamamen benim tarafımca yazıldı.
Bilmediğim yerleri W2Scholl sitesinden öğrendim. Kodun yorum satırlarında yapay zeka yardımı oldu. 
