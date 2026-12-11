# Maliyet, Fizibilite, Aidat Modeli ve Sözleşmeler

## 1. 2026 Yapı Yaklaşık Birim Maliyetleri (ÇŞİDB Tebliği, RG 03.02.2026 sayı 33157; KDV hariç, TL/m²)
Bu değerler **mimarlık-mühendislik hizmet bedelleri, yapı denetim bedeli, harçlar, ruhsat ve müteahhit yeterlik** hesaplarında kullanılan resmî birimlerdir; **gerçek piyasa inşaat maliyeti değildir**. 2027 tebliği genelde Ocak sonu–Şubat başında yayımlanır.

| Grup | TL/m² | Konut ve ilgili örnekler |
|---|---|---|
| I-A | 2.600 | basit tarım yapıları, pergola, 3 m'ye kadar bahçe duvarı |
| I-B | 3.900 | ağıl, cam sera, kalıcı yardımcı yapılar |
| I-C | 4.200 | su deposu, istinat duvarı, palplanş, EV şarj istasyonu |
| I-D | 4.800 | güneş enerji santrali |
| II-A | 8.100 | genel depolar, iskele, tarımsal endüstri |
| II-B | 12.500 | geçici yapılar, konteyner kent, hangar, halı saha |
| II-C | 15.100 | bağ/yayla/köy evleri (brüt < 200 m²), bungalov, hafif sanayi (0–500 kg/m²) |
| **III-A** | **19.800** | **apartman tipi konut 3 kata kadar (dahil)**; garaj ve katlı otopark; kreş |
| **III-B** | **21.050** | **3 katı aşan, yapı yüksekliği ≤ 21,50 m konutlar**; müstakil/ikiz konut (bağımsız bölüm brüt < 200 m²); 3 kata kadar iş merkezi; apart otel |
| **III-C** | **23.400** | **yapı yüksekliği 21,50–30,50 m konutlar**; müstakil/ikiz konut (200–500 m²); 21,50 m'ye kadar iş merkezi; yurt |
| **IV-A** | **26.450** | **yapı yüksekliği 30,50–51,50 m konutlar**; 25.000 m² altı AVM; 21,50–30,50 m iş merkezi |
| **IV-B** | **33.900** | **51,50 m üstü konutlar**; müstakil/ikiz konut (≥ 500 m²); 30,50–51,50 m iş merkezi |
| IV-C | 40.500 | ≥ 25.000 m² AVM, < 200 yataklı hastane, 3 yıldızlı otel |
| V-A | 42.350 | karma kullanım (AVM + ofis/konut); 51,50 m üstü iş merkezi |
| V-B | 43.850 | 200–400 yataklı hastane, 4 yıldızlı otel |
| V-C | 48.750 | opera, müze, kongre merkezi, restorasyon |
| V-D | 53.500 | havalimanı terminali, 5 yıldızlı otel, şehir hastanesi |
| V-E | 103.500 | rüzgâr enerji santrali |

Karma yapılarda en yüksek sınıf ya da alan ağırlıklı hesap — tebliğin genel hükmüne bak. Örnek: 2025'te III-A 17.100 TL/m² idi (≈ %16 artış).

## 2. Gerçek maliyet tahmini — yöntem
1. **Resmî birim maliyet** yalnız alt referanstır. Piyasa maliyetini yerel teklif, son ihaleler, ÇŞİDB birim fiyat pozlarıyla yapılmış yaklaşık keşif veya benzer projelerin kesin hesaplarından türet. Kullanıcıya "il/ilçenizde benzer işlerin m² maliyeti nedir?" diye sor; bilinmiyorsa resmî değerin 1,2–1,7 katını **senaryo bandı** olarak kullan ve bunun bir varsayım olduğunu açıkça yaz [DOĞRULA: yerel piyasa].
2. **Maliyet kırılımı (konut, anahtar teslim, arsa hariç — tipik orantılar)**:
   - Kaba inşaat (hafriyat, temel, betonarme, duvar, çatı taşıyıcı): %35–42
   - İnce inşaat (sıva, şap, cephe/mantolama, doğrama, kapı, zemin-duvar kaplama, boya, mutfak-banyo): %30–36
   - Mekanik tesisat (sıhhi, ısıtma, doğalgaz, havalandırma, yangın): %11–15
   - Elektrik (kuvvetli, zayıf akım, asansör hariç/dahil): %6–9
   - Asansör: %2–4
   - Çevre düzenleme, altyapı bağlantıları, peyzaj: %3–6
3. **Yumuşak maliyetler (inşaat bedeline ek)**:
   - Projeler ve müellif hizmetleri: %3–5 (tebliğ/oda tarifesine göre)
   - Zemin etüdü, harita, aplikasyon: %0,3–0,8
   - Yapı denetim bedeli: **resmî yaklaşık maliyet × %1,75–3,50**
   - Ruhsat, iskân harçları, katılım payları, otopark bedeli (varsa), altyapı bağlantı bedelleri (su, kanal, elektrik, doğalgaz abonelik): %1–3
   - Kooperatif genel giderleri (personel, muhasebe, avukat, kontrol mühendisi, genel kurul, bakanlık temsilcisi): %2–4
   - Finansman giderleri (kredi faizi, teminat): projeye göre
   - KDV: müteahhidin kooperatife faturası — 150 m² altı konutlarda indirimli oran şartları, diğerlerinde %20 (04 dosyası) [DOĞRULA]
   - Beklenmeyen giderler: %5–10 (yüksek enflasyonda üst sınır)
4. **Arsa**: satın alma bedeli + tapu masrafları (muafiyet kontrolü) + emlak vergisi + DOP/terk + yıkım (varsa).

## 3. Fizibilite — adım adım (`scripts/fizibilite.py` ile)
Girdiler: net parsel alanı (DOP sonrası), KAKS, TAKS, kat adedi/Hmax, emsal dışı alan oranı (varsayılan %25), bodrum otopark katı sayısı, ortalama daire brüt alanı, ticari alan payı, birim maliyet (resmî veya piyasa), piyasa çarpanı, yumuşak maliyet oranı, arsa bedeli, ortak sayısı, inşaat süresi (ay), aylık enflasyon varsayımı.
Çıktılar: emsal alanı, toplam brüt inşaat alanı, daire sayısı, otopark ihtiyacı (daire büyüklüğüne göre), otopark alanı ihtiyacı (araç başı ~25–30 m² manevra dahil), toplam maliyet (bugünkü ve enflasyonlu nominal), daire başı maliyet, aylık aidat (sabit reel / nominal artan), yapı denetim bedeli tahmini.
Kontroller: TAKS × parsel ≥ taban alanı; kat adedi × taban alanı ≈ emsal; otopark bodrumda sığıyor mu?

## 4. Aidat ve finansman modeli (kooperatife özgü)
- **Temel denklem**: Ortak başına toplam ödeme = (arsa + inşaat + yumuşak maliyetler + genel gider + beklenmeyen − ticari birim satış geliri) / ortak sayısı, ± şerefiye.
- **Enflasyon riski**: Sabit nominal aidat yüksek enflasyonda kooperatifi finansman açığına sokar → inşaat durur. Çözümler (genel kurul kararıyla):
  1. **Endeksli aidat**: Aₜ = A₀ × (Endeksₜ / Endeks₀). Endeks: TÜİK **İnşaat Maliyet Endeksi** (bina) veya Yİ-ÜFE; dönem: aylık/çeyreklik; baz ay ve yayın gecikmesi tanımlı.
  2. **Dönemsel revizyon**: her olağan/olağanüstü genel kurulda kalan maliyete göre yeniden hesap.
  3. **Malzeme fonu / ön alım**: demir-çimento gibi kalemlerde erken alım (depolama ve kalite riski).
  4. **Peşinat + taksit + kredi** karması; kredi için ipotek ve ortak bazlı borç dağılımı.
- **Eşitlik ilkesi**: Geç giren ortaktan alınacak bedel, mevcut ortakların ödemelerinin **güncellenmiş** toplamına eşit olmalı (genel kurul kararıyla formül). Aksi hâlde eski ortaklar aleyhine eşitsizlik → iptal davası riski.
- **Gecikme yaptırımı**: genel kurul kararlı, ölçülü gecikme faizi; çıkarma prosedürü (02/03).
- **Nakit akış tablosu**: aylık gelir (aidat tahsil oranı ~%85–95 varsay) – gider (hakediş planı) → kümülatif bakiye; negatif dönemler için kredi/ek aidat kararı.

## 5. İnşaat yöntemi ve sözleşme tipleri
| Model | Avantaj | Risk | Kooperatif için not |
|---|---|---|---|
| **Anahtar teslim götürü bedel** | maliyet ve süre öngörülebilir | müteahhit kalite düşürme eğilimi; enflasyonda iflas/terk | ayrıntılı şartname + malzeme listesi + fiyat farkı/ revizyon maddesi şart |
| **Birim fiyatlı** | gerçek metraj kadar ödeme | metraj şişirme, toplam bedel belirsiz | güçlü kontrol mühendisi gerekir |
| **Maliyet + kâr (%)** | şeffaf, hızlı başlangıç | müteahhidin maliyeti düşürme motivasyonu yok | tavan bedel ve açık defter denetimi |
| **Emanet (kooperatif kendisi)** | en ucuz potansiyel | yönetim, kalite, İSG, vergi riski | yine yetki belgeli müteahhit/şantiye şefi şart (06) |
| **Kat karşılığı (arsa karşılığı)** | kooperatif nakit ihtiyacı azalır | ortak dışı işlem → vergi muafiyeti riski (04), daire sayısı azalır | genel kurul kararı + noterde düzenleme şeklinde sözleşme |

### Müteahhit sözleşmesi — zorunlu maddeler kontrol listesi
1. Taraflar ve yetki (kooperatifi iki yetkili imzası, YK kararı, genel kurul inşaat yöntemi kararı ekte).
2. İşin tanımı: ruhsat projeleri, uygulama projeleri, **mahal listesi ve teknik şartname** (marka/model veya performans + muadil), metraj/keşif eki.
3. Bedel, KDV ve stopaj, ödeme planı (hakediş dönemleri, seviye tespitine bağlı ödeme), avans ve mahsubu.
4. **Fiyat farkı / revizyon formülü** (endeks, baz ay, eşik) veya sabit fiyat açıkça.
5. Süre, iş programı, kilometre taşları; **gecikme cezası** (günlük ‰), mücbir sebep ve süre uzatımı.
6. Teminatlar: kesin teminat mektubu (bedelin %5–10'u), hakediş kesintisi (%5–10), avans teminatı; iade koşulları.
7. Kalite: malzeme onay prosedürü, numune, test sorumluluğu, yapı denetim ve kontrol mühendisi talimatlarına uyum.
8. İş artışı/azalışı, değişiklik emri prosedürü (yazılı, fiyatlı, süreli), birim fiyatı olmayan iş.
9. İSG sorumluluğu, sigortalar (inşaat all-risk, işveren mali mesuliyet, 3. şahıs), komşu yapı hasarı.
10. Taşeron kullanımı ve onayı; SGK, vergi borcundan kooperatifin sorumlu olmaması (ilişiksizlik şartı hakedişte).
11. Geçici kabul, eksik/kusur listesi, kesin kabul (ör. 12 ay sonra), garanti ve ayıp sorumluluğu (TBK m.478 — 5 yıl; ağır kusurda 20 yıl), yapı denetimin 15 yıllık sorumluluğu ayrı.
12. Fesih sebepleri (iş bırakma, gecikme eşiği, iflas), fesihte tespit, şantiyenin teslimi, teminatın gelir kaydı.
13. Uyuşmazlık: yetkili mahkeme/tahkim, delil tespiti; bildirim adresleri; damga vergisi (kooperatif tarafı muafiyeti).

## 6. İhale usulü (kooperatif içi)
- Genel kurul kararıyla belirlenen usul (açık/ davetli ihale), ihale komisyonu (YK + denetçi + teknik üye), şartname ve teklif mektubu, geçici teminat, yeterlik kriterleri (yetki belgesi grubu, iş deneyimi, mali tablolar), teklif açma tutanağı, **aşırı düşük teklif sorgusu** (birim fiyat analizleri), sözleşmeye davet. Kamu İhale Kanunu uygulanmaz ama ilkeleri (rekabet, eşitlik, şeffaflık) kooperatif yönetiminin sorumluluğu açısından iyi uygulamadır.

## 7. Satış/değer tarafı
- Kooperatif konutu piyasa değerinin altında maliyete mal olmayı hedefler (müteahhit kârı ve satış pazarlaması yok). Ticari birimlerin (dükkan) dışarıya satışı → ortak dışı işlem; genel kurul kararı + vergi analizi (04).
- Değerleme: SPK lisanslı değerleme raporu (kredi, kesin maliyet tartışmaları, ayrılan ortak hesapları için).
