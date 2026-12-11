# Yapı Kooperatifi Uzmanı — Claude Skill

Türkiye'de **yapı kooperatifleri** ile **inşaat, imar ve mimari** konularında Claude'u uzman bir danışman gibi çalıştıran skill paketi.

Paket yalnızca Türkiye mevzuatına göre hazırlanmıştır (1163 sayılı Kooperatifler Kanunu, İmar Kanunu, Planlı Alanlar İmar Yönetmeliği, TBDY 2018 vb.); bu yüzden tüm içerik Türkçedir.

> **Bilgi tarihi: Aralık 2026.** Mevzuat sık değişir. Bu paket avukat, mali müşavir, statik proje müellifi veya mimarın görüşü yerine geçmez. İmza gerektiren işler için ilgili meslek insanına başvurun.

---

## Neler yapar?

**Kooperatif hukuku**
- 1163 sayılı Kooperatifler Kanunu madde madde: 7339, 7511 ve 7579 sayılı kanunlarla gelen değişiklikler dahil.
- Etaplı kooperatiflerde tapu devri yasağı (ek madde 6, 22.05.2026).
- Anasözleşme intibakı (geçici madde 9, son gün 26.10.2026) ve intibak etmeyen kooperatiflerin durumu.
- Örnek anasözleşmeye göre işleyiş: genel kurul, yönetim ve denetim kurulu, KOOPBİS, Bakanlık temsilcisi, kura, kesin maliyet, ferdileşme, tasfiye.
- Uyuşmazlıklar: ortaklıktan çıkma ve çıkarma, aidat takibi, ayrılan ortağa iade, genel kurul kararının iptali, yönetici sorumluluğu.
- Vergi: kurumlar vergisi muafiyeti, KDV, stopaj, harç.

**İnşaat, imar ve mimari**
- İmar Kanunu ve Planlı Alanlar İmar Yönetmeliği (Ocak ve Temmuz 2026 değişiklikleri): TAKS, KAKS (emsal), çekme mesafeleri, asansör, otopark, ruhsat ve iskân süreci.
- Yapı denetimi: 2025 yönetmelik değişikliği ve 7579 sayılı Kanun (beton üreticisi cezaları, zemin etüt kuruluşları).
- Deprem ve betonarme: TBDY 2018, TS 500 detay kuralları, zemin ve temel, beton/donatı kalite kontrolü, şantiye kontrol listeleri.
- Mimari: oda ölçüleri, yangın güvenliği, erişilebilirlik, enerji ve yalıtım, akustik, site planlama.
- 2026 yapı yaklaşık birim maliyetleri, fizibilite, aidat modeli, müteahhit sözleşmesinde bulunması gereken maddeler.
- Kentsel dönüşüm (6306) ve Kat Mülkiyeti Kanunu.

**Hazır belge taslakları**
- Genel kurul çağrısı, gündem, Bakanlık temsilcisi dilekçesi, noter ihtarnamesi, çıkarma kararı, itiraz dilekçesi, ortaklık devir sözleşmesi, ihale şartnamesi, genel kurul tutanağı.

**Hesap betikleri**
- `scripts/fizibilite.py`: İmar değerlerinden (parsel alanı, TAKS, KAKS, kat adedi) şunları hesaplar:
  - emsal alanı ve toplam inşaat alanı
  - daire sayısı ve otopark ihtiyacı
  - 2026 birim maliyetleriyle toplam maliyet
  - ortak başına maliyet ve enflasyona bağlı aidat planı
- `scripts/sureler.py`: Kaçırılınca hak kaybına yol açan süreleri hesaplar. Genel kurul takvimi, ihtar ve çıkarma süreleri, iptal davası son günü, olağan genel kurul ve intibak tarihleri. Resmî tatilleri hesaba katar.

---

## Kurulum

### Claude (claude.ai / masaüstü uygulaması)
1. Bu sayfada yeşil **Code** düğmesine, ardından **Download ZIP**'e tıklayın.
2. Claude'da **Ayarlar → Yetenekler (Capabilities) → Skills** bölümünden indirdiğiniz ZIP dosyasını yükleyin. Kuruluşunuzun yönetici ayarları bu seçeneği kapatmış olabilir.

### Claude Code
Bu depoyu skill klasörünüze kopyalayın:

```bash
git clone https://github.com/msselcuk4242-glitch/yapi-kooperatifi-uzmani.git ~/.claude/skills/yapi-kooperatifi-uzmani
```

---

## Kullanım örnekleri

Skill, kooperatif, imar veya inşaat ile ilgili sorularda kendiliğinden devreye girer. Doğrudan çağırmak için `/yapi-kooperatifi-uzmani` yazabilirsiniz.

- "Aidatımı 2 ay geciktirdim, kooperatif beni ortaklıktan çıkarabilir mi?"
- "Genel kurulu 28 Haziran'da yapacağız, çağrıyı ve Bakanlık temsilcisi başvurusunu en geç ne zaman yapmalıyız?"
- "Kooperatifimiz anasözleşme intibakını yapmadı, şimdi ne olacak?"
- "622 m² parsel, emsal 1,50, TAKS 0,40, 5 kat. Kaç daire çıkar, maliyeti ne olur?"
- "Müteahhitle anahtar teslim sözleşme imzalayacağız, hangi maddeler mutlaka olmalı?"
- "Ortağa noter ihtarnamesi taslağı hazırla."

Betikleri doğrudan da çalıştırabilirsiniz:

```bash
python3 scripts/fizibilite.py --parsel 622 --kaks 1.5 --taks 0.40 --kat 5 --daire-brut 100 --arsa 15000000 --ay 24
python3 scripts/sureler.py genel-kurul --tarih 28.06.2027
python3 scripts/sureler.py ihtar --vade 01.03.2027 --ihtar1-teblig 10.04.2027
```

---

## Klasör yapısı

```
SKILL.md                         Skill'in ana talimatları ve hangi konuda hangi dosyaya bakılacağı
references/
  01-kooperatifler-kanunu.md     1163 s.K. madde haritası, 2021–2026 değişiklikleri, cezalar
  02-anasozlesme-ve-isleyis.md   Örnek anasözleşme, genel kurul, KOOPBİS, kura, ferdileşme, tasfiye
  03-uyusmazliklar-ve-ictihat.md Çıkarma, iade, iptal davası, yönetici sorumluluğu, süre tablosu
  04-vergi-ve-mali.md            Kurumlar vergisi, KDV, stopaj, harç, muhasebe
  05-imar-ve-ruhsat.md           İmar Kanunu, PAİY 2026, otopark, ruhsat, iskân
  06-yapi-denetimi-ve-meslekler.md Yapı denetimi, müteahhit yetki belgesi, şantiye şefi, zemin etüdü
  07-insaat-muhendisligi.md      TBDY 2018, TS 500, zemin, kalite kontrol, hakediş
  08-mimari-tasarim.md           Ölçüler, yangın, erişilebilirlik, enerji, akustik
  09-maliyet-ve-fizibilite.md    2026 birim maliyetleri, fizibilite, aidat modeli, sözleşmeler
  10-kentsel-donusum-kat-mulkiyeti.md 6306, KMK, toplu yapı, site işletme kooperatifi
  11-belge-sablonlari.md         Dilekçe, ihtarname, karar ve sözleşme taslakları
scripts/
  fizibilite.py                  Fizibilite ve aidat hesabı
  sureler.py                     Kooperatif süre hesapları
```

---

## Önemli uyarılar

- **[DOĞRULA] işaretli satırlar:** Kaynakların çeliştiği veya sık değişen bilgilerdir (otopark eşikleri, KDV oranları, bazı yönetmelik ölçüleri gibi). Kullanmadan önce mevzuat.gov.tr ve Resmî Gazete'den teyit edin.
- **Birim maliyetler:** 2026 yapı yaklaşık birim maliyetleri **resmî hesap birimleridir**, gerçek piyasa maliyeti değildir.
- **Yerel kurallar:** Belediye imar yönetmelikleri ve plan notları, genel yönetmelikten farklı hüküm koyabilir. Her parsel için imar durumu belgesi alın.

## Katkı

Mevzuat değiştiğinde güncellemeler için issue açabilir veya pull request gönderebilirsiniz. Lütfen değişikliğin dayanağını (Resmî Gazete tarihi ve sayısı) belirtin.

## Kaynaklar

- [Mevzuat Bilgi Sistemi](https://www.mevzuat.gov.tr)
- [Resmî Gazete](https://www.resmigazete.gov.tr)
- [Çevre, Şehircilik ve İklim Değişikliği Bakanlığı](https://csb.gov.tr)
- [AFAD Türkiye Deprem Tehlike Haritası](https://tdth.afad.gov.tr)
