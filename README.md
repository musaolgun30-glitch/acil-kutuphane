# Acil Kütüphane

İnternet ve altyapı çöktüğünde bile çalışan Android uygulaması. İçinde resimli Türkçe Vikipedi ve acil durum kütüphanesi (ilk yardım, su, barınak, elektrik, mühendislik, botanik, yön bulma, iletişim) bulunur. Tek arama kutusundan hepsinde arama yapılır.

Uygulama, açık kaynaklı [Kiwix](https://www.kiwix.org) altyapısıyla derlenir.

## Klasörler
- `acil/` – uygulamanın adı, ayarları ve simgeleri
- `icerik/acil-kutuphane.html` – acil durum yazıları (tarayıcıda açılıp düzenlenebilir)
- `icerik/birlestir.py` – yazıları ve Vikipedi'yi tek içerik dosyasında birleştirir
- `.github/workflows/` – GitHub'ın uygulamayı ve içeriği otomatik hazırlayan tarifleri

## Hazırlama
1. **Actions** sekmesi → **Uygulamayı derle (APK)** → **Run workflow**. Yaklaşık 20–40 dakika sürer.
2. **Actions** sekmesi → **İçerik dosyasını hazırla** → sürümü seç (`maxi` = resimli) → **Run workflow**. Birkaç saat sürebilir.
3. Hazır dosyalar **Releases** bölümünde görünür.

Kurulum için `KURULUM.md` dosyasına bakın.

## Yeni yazı eklemek
`icerik/acil-kutuphane.html` dosyasını tarayıcıda açıp yazı ekleyin, ⚙ menüsünden “Paketi indir” ile yeni dosyayı alın ve bu depodaki aynı adlı dosyanın yerine yükleyin. Ardından içerik dosyasını yeniden hazırlayın.

Lisans: Kiwix GPLv3; Vikipedi içeriği CC BY-SA.
