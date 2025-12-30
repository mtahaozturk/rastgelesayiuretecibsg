import random


# 1. Anahtar_Olustur(giris_sifresi)
def Anahtar_Olustur(giris_sifresi):
    """
    Girilen şifreyi baz alarak deterministik bir şekilde
    rastgele sayılardan oluşan bir anahtar dizisi oluşturur.
    """
    random.seed(giris_sifresi)  # Şifreye göre sabit üretim sağlar
    # 16 byte (128 bit) boyutunda anahtar listesi
    return [random.randint(0, 255) for _ in range(16)]


# 2. Sifreleme_Yap(veri, anahtar_dizisi)
def Sifreleme_Yap(veri, anahtar_dizisi):
    """
    Veriyi alır, XOR işlemine sokar ve sonrasında
    yerini değiştirerek (permütasyon) şifreli metni döner.
    """
    gecici_liste = []
    for k in range(len(veri)):
        # XOR İşlemi (Değer değiştirme)
        deger = ord(veri[k]) ^ anahtar_dizisi[k % len(anahtar_dizisi)]
        gecici_liste.append(deger)

    # Blok üzerinde yer değiştirme (Listeyi ters çevirme)
    gecici_liste = gecici_liste[::-1]

    # Hex formatına çevirip string olarak birleştiriyoruz
    return "".join([f"{x:02x}" for x in gecici_liste])


# 3. Cozme_Islemi(sifreli_veri, anahtar_dizisi)
def Cozme_Islemi(sifreli_veri, anahtar_dizisi):
    """
    Şifreli veriyi alır, işlemleri geri sararak
    orijinal metni ortaya çıkarır.
    """
    # Hex string'i sayı listesine geri çevir
    sayi_listesi = [int(sifreli_veri[i:i + 2], 16) for i in range(0, len(sifreli_veri), 2)]

    # Yer değiştirmeyi geri al (Ters çevrilmişi tekrar çevir)
    sayi_listesi = sayi_listesi[::-1]

    cozulen_yazi = ""
    for k in range(len(sayi_listesi)):
        # XOR işlemini geri al
        orijinal_kod = sayi_listesi[k] ^ anahtar_dizisi[k % len(anahtar_dizisi)]
        cozulen_yazi += chr(orijinal_kod)

    return cozulen_yazi


# --- KULLANIM ÖRNEĞİ ---
sifre = "Proje2026"
uretilmis_anahtar = Anahtar_Olustur(sifre)

girilen_mesaj = "Kriptografi Odevi"
sifreli_hal = Sifreleme_Yap(girilen_mesaj, uretilmis_anahtar)
cozulmus_hal = Cozme_Islemi(sifreli_hal, uretilmis_anahtar)

print(f"Anahtar: {uretilmis_anahtar}")
print(f"Şifreli: {sifreli_hal}")
print(f"Çözülen: {cozulmus_hal}")