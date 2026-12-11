# İnşaat Mühendisliği — Deprem, Betonarme, Zemin, Kalite, Şantiye

Kapsam: kooperatif yöneticisinin/danışmanının teknik olarak doğru soru sorması, proje ve şantiyeyi denetleyebilmesi, müteahhit tekliflerini değerlendirebilmesi. **Statik proje ve hesap onayı yetkili inşaat mühendisinin işidir**; buradaki kurallar kontrol ve ön boyutlandırma içindir.

Ana mevzuat/standartlar: **Türkiye Bina Deprem Yönetmeliği (TBDY 2018, yürürlük 1.1.2019)**; **TS 500 (2000, değ.)** Betonarme Yapıların Tasarım ve Yapım Kuralları; **TS 498** yükler; **TS EN 206 + TS 13515** beton; **TS 708** donatı çeliği; **TS EN 1997** / Zemin ve Temel Etüdü Uygulama Esasları; **Çelik Yapılar Yönetmeliği (2018)**; **Yığma** TBDY Bölüm 11; **Deprem Bölgelerinde Yapılacak Binalar Hakkında Yönetmelik (2007)** — eski binaların değerlendirmesinde referans; **Riskli Yapıların Tespit Edilmesine İlişkin Esaslar (RYTEİE 2019)** — 6306.

## 1. TBDY 2018 temel kavramlar
- **Deprem yer hareketi düzeyleri**: DD-1 (%2/50 yıl, 2475 yıl dönüş — en büyük), **DD-2 (%10/50 yıl, 475 yıl — standart tasarım)**, DD-3 (%50/50 yıl, 72 yıl), DD-4 (%68/50 yıl, 43 yıl — servis).
- Spektral ivmeler: AFAD **Türkiye Deprem Tehlike Haritası** (tdth.afad.gov.tr) → koordinata göre **SS** (0,2 s) ve **S1** (1,0 s), PGA. Yerel zemin katsayıları FS, F1 → **SDS = SS·FS**, **SD1 = S1·F1**. Eski "deprem bölgesi 1–5" sistemi kalktı; konuşurken mutlaka parsele özel SDS/SD1 iste.
- **Yerel zemin sınıfları** (Vs30): ZA sağlam kaya (>1500 m/s), ZB az ayrışmış kaya (760–1500), ZC sıkı kum-çakıl/sert kil, ayrışmış kaya (360–760), ZD orta sıkı kum, katı kil (180–360), ZE gevşek kum, yumuşak kil (<180), **ZF** sahaya özel zemin davranış analizi gerektiren (sıvılaşabilir, hassas kil, organik >3 m vb.).
- **Bina kullanım sınıfı (BKS) ve önem katsayısı I**: BKS1 (hastane, okul, itfaiye, enerji, tehlikeli madde — I=1,5), BKS2 (AVM, stadyum, sinema gibi kalabalık — I=1,2), **BKS3 konut, işyeri, otel — I=1,0**.
- **Deprem tasarım sınıfı (DTS)** (BKS2-3 için, DD-2 SDS'ye göre): SDS < 0,33 → DTS 4; 0,33 ≤ SDS < 0,50 → DTS 3; 0,50 ≤ SDS < 0,75 → DTS 2; SDS ≥ 0,75 → DTS 1. (BKS1 için 1a–4a.)
- **Bina yükseklik sınıfı (BYS)** — DTS 1, 1a, 2, 2a için HN (temel üstünden) sınırları: BYS1 > 70 m; BYS2 56–70; BYS3 42–56; BYS4 28–42; BYS5 17,5–28; BYS6 10,5–17,5; BYS7 7–10,5; BYS8 ≤ 7 m. (DTS 3–4'te sınırlar daha yüksek [DOĞRULA: Tablo 3.3].) BYS1 binalar "yüksek bina" — performansa göre tasarım ve bağımsız denetim.
- **Performans hedefi (yeni konut, BKS3)**: DD-2'de **Kontrollü Hasar (KH)** — dayanıma göre tasarım (DGT) ile sağlanır; BYS1'de ek olarak DD-1'de Göçmenin Önlenmesi (GÖ), DD-4'te Kesintisiz Kullanım (KK)/Sınırlı Hasar (SH) değerlendirmesi [DOĞRULA: Tablo 3.4].
- **Taşıyıcı sistem katsayıları R (davranış), D (dayanım fazlalığı)**: Tablo 4.1'den sistem türüne göre. Konut tipik: süneklik düzeyi yüksek (SDY) betonarme çerçeve R=8, D=3; SDY perde-çerçeve (karma) ve perdeli sistemler R≈6–7, D≈2,5 [DOĞRULA: Tablo 4.1 satırı]. DTS 1–2'de **süneklik düzeyi yüksek** sistem zorunluluğu (bazı istisnalar).
- **Düzensizlikler**: A1 burulma (ηbi > 1,2; > 2 ise yasak/DTS'ye göre), A2 döşeme süreksizliği (boşluk > alanın 1/3'ü), A3 planda çıkıntılar; B1 zayıf kat (ηci < 0,80), **B2 yumuşak kat** (ηki > 2,0), B3 taşıyıcı eleman süreksizliği (kolonun kirişe oturması — DTS 1–2'de sınırlı/yasak). Mimari tasarımda bunlardan kaçın (bkz. 08).
- **Göreli kat ötelemesi sınırı**: dolgu duvarlar taşıyıcı sisteme bitişikse λ·(δmax/h) ≤ 0,008κ; esnek bağlantılıysa ≤ 0,016κ (betonarmede κ=1) [DOĞRULA: 4.9.1].
- **Güçlü kolon–zayıf kiriş**: düğümde (Mra + Mrü) ≥ 1,2 (Mri + Mrj).
- **Kısa kolon**: bant pencere, merdiven sahanlığı, kot farkı nedeniyle kolonun kısalması → kesme kırılması riski; tasarımda tanımlanmalı, uygulamada sonradan duvar/bant pencere değişikliği yapılmamalı.
- **Deprem derzi**: bitişik bloklar arasında; yükseklik ve ötelemeye göre min derz (tipik ≥ 30 mm + kat başına artış) [DOĞRULA: 4.11].

## 2. Betonarme detay kuralları (TBDY 2018 Bölüm 7 + TS 500 — kontrol için)
**Malzeme**
- Beton: deprem etkisindeki taşıyıcı elemanlarda **en az C25/30**; pratikte konut için **C30/37** yaygın ve önerilir; agresif zemin/yeraltı suyunda sülfata dayanıklı çimento ve daha yüksek sınıf.
- Donatı: **B420C** (S420) ve **B500C**; nervürsüz S220 boyuna donatıda yasak. Etriye/çiroz de nervürlü.
**Kolonlar (SDY)**
- Dikdörtgen kesitte kısa kenar ≥ **300 mm**, alan ≥ **75.000 mm²**; daire kesit çapı ≥ 350 mm.
- Eksenel yük sınırı: Ndm ≤ **0,40·Ac·fck**.
- Boyuna donatı oranı **%1 – %4**; bindirmeli ekler kolon orta bölgesinde.
- Sarılma bölgesi uzunluğu ≥ max(kesitin büyük boyutu, serbest yükseklik/6, 500 mm); etriye aralığı ≤ min(kısa kenar/3, 150 mm), ≥ 50 mm; orta bölgede ≤ min(kısa kenar/2, 200 mm). Etriye çapı ≥ Ø8; **135° kanca**, kanca boyu ≥ 6Ø ve 80 mm (nervürlü) [DOĞRULA: 7.3.4].
- Kolon–kiriş birleşim bölgesinde de etriye devam eder (en sık şantiye hatası).
**Kirişler**
- Genişlik ≥ **250 mm**; yükseklik ≥ max(300 mm, 3 × döşeme kalınlığı), ≤ 3,5 × genişlik ve serbest açıklık/4 [DOĞRULA].
- Sarılma bölgesi (mesnetten 2h) etriye aralığı ≤ min(h/4, 8Ø boyuna, 150 mm); ilk etriye yüzden ≤ 50 mm; açıklık ortasında ≤ d/2.
- Mesnette alt donatı ≥ üst donatının %50'si (SDY) [DOĞRULA].
**Perdeler**
- Gövde kalınlığı ≥ max(200 mm, kat serbest yüksekliği/20) [DOĞRULA: 7.6.1 — SDY]; gövde yatay ve düşey donatı oranı her biri ≥ **%0,25**; uç bölgeler (sargılı) perde boyunun en az %20'si veya 2 × kalınlık; perdeler temele kadar kesintisiz.
**Döşemeler (TS 500)**
- Tek doğrultuda çalışan plak: h ≥ ℓn/25 (basit), /30 (bir ucu sürekli), /35 (iki ucu sürekli), konsolda ℓ/12; min **80 mm** (araç trafiğinde 120 mm) [DOĞRULA: TS 500 11.2].
- Kirişsiz (plak) döşemelerde zımbalama kontrolü kritik; TBDY'de kirişsiz döşemeli sistemler deprem yükünü perdeler taşıyacak şekilde.
- Asmolen (dişli) döşeme: diş aralığı ≤ 700 mm, tabla ≥ 50 mm ve ≥ aralık/10 [DOĞRULA].
**Paspayı (net beton örtüsü, tipik)**
- Döşeme 20 mm; kiriş-kolon 25–30 mm; perde 20–25 mm; toprakla temas eden temel 50 mm. Çevre etki sınıfına (TS EN 206: XC, XD, XS, XA) göre artırılır. Mesafe takozları (plastik/beton) zorunlu, tuğla parçası kabul edilmez.
**Bindirme ve kenetlenme**: ℓb ≈ (0,12·fyd/fctd)·Ø ≥ 20Ø; bindirme ≥ 1,0–1,5 ℓb (kesitteki eklenen oran ve kanca durumuna göre). Kritik bölgelerde bindirme yasak (kolon uç bölgesi, kiriş mesnet bölgesi).

## 3. Kaba ölçüler — tekliften kontrol için (konut, deprem bölgesi, ruhsatlı brüt m² başına)
| Kalem | Tipik aralık (perde-çerçeve, 4–12 kat) |
|---|---|
| Beton | 0,35 – 0,50 m³/m² (radye temel dahil üst sınıra yakın) |
| Donatı | 40 – 60 kg/m² (yüksek SDS'de ve perdeli sistemde üst sınır) |
| Kalıp | 2,5 – 3,5 m²/m² |
| Duvar (bimsblok/tuğla/gazbeton) | 0,9 – 1,3 m² duvar / m² inşaat |
| Sıva (iç) | 2,5 – 3,2 m²/m² |
Teklifteki metrajlar bu aralıkların çok dışındaysa sor (aşırı düşükse kalite/proje riski; aşırı yüksekse şişirme). Aralıklar **genel tecrübe değerleridir**, projeye özgü metraj esastır.

## 4. Zemin ve temel
- **Zemin etüdü** (ruhsata esas): sondaj sayısı ve derinliği yapı alanı ve kat sayısına göre (tipik apartman: en az 3 sondaj; derinlik temel altından ≥ 1,5–2 × temel genişliği veya radyede yapı genişliği, kat sayısı arttıkça ≥ 20–30 m) [DOĞRULA: Zemin ve Temel Etüdü Uygulama Esasları]; SPT, presiyometre/CPT gerektiğinde; **Vs30** için jeofizik (MASW/ReMi, kuyu içi); laboratuvar (indeks, konsolidasyon, kesme, şişme, sülfat-klorür); yeraltı suyu seviyesi; **sıvılaşma analizi** (doygun gevşek kum/silt, ZE/ZF); şişen kil; dolgu.
- 7579 ile **etüt kuruluşu sistemi** ve sahte rapor cezaları (06).
- **Temel tipleri**: bağ kirişli tekil (az katlı, sağlam zemin), sürekli (mütemadi) temel, **radye** (kirişli/kirişsiz — orta-yüksek konutta en yaygın), **kazıklı / zemin iyileştirmeli** (jet-grout, taş kolon, DSM) zayıf zeminde. TBDY Bölüm 16: tekil temeller her iki doğrultuda bağ kirişleriyle bağlanmalı.
- **Su yalıtımı**: bodrum perdesi ve radye altı (bohçalama) membran, koruma betonu, drenaj (perde drenajı, çakıl, drenaj borusu); su yalıtımı ile ısı yalıtımının sürekliliği.
- **Kazı ve iksa**: komşu bina temeline yakın kazılarda iksa projesi (fore kazık, ankraj, palplanş, mini kazık), komşu bina tespiti (fotoğraf, çatlak ölçümü, noter), aplikasyon ve kot kontrolü, yeraltı suyu düşürme.

## 5. Beton işleri — kalite kontrol
- Hazır beton: sevk irsaliyesi (sınıf, kıvam, Dmax, çevre sınıfı, katkı, saat), **karekodlu irsaliye + mikser etiketi** (7579 cezası), TS 13515 uygunluk.
- **Numune**: yapı denetim gözetiminde her döküm/her bölüm ve hacme bağlı olarak (tipik: her 50 m³'te bir numune takımı; her takım 6 küp/silindir — 7 ve 28 gün) [DOĞRULA: Yapı Denetimi Uygulama Yönetmeliği eki]; laboratuvar yapı denetim kuruluşununki veya yetkili.
- Taze beton: kıvam (slump) S3–S4 tipik; sahada **su eklemek yasak**; beton sıcaklığı 5–32 °C; döküm yüksekliği ≤ 1,5 m (aşarsa hortum/şut); vibratörle sıkıştırma (aşırı vibrasyon segregasyon).
- Kür: en az 7 gün nemli kür (sıcak havada ıslak telis/su, kür membranı); soğuk havada (<5 °C) koruma, ısıtma, priz hızlandırıcı; donma riski.
- Kalıp alma süreleri: yan kalıplar 1–3 gün; döşeme/kiriş alt kalıpları ≥ 7–14 gün ve dikmeler (destek) 21–28 gün, sıcaklığa göre [DOĞRULA: TS 500 / şartname].
- Sertleşmiş beton şüphesi: karot (TS EN 12504-1, TS EN 13791), Schmidt çekici yalnız ön bilgi.

## 6. Donatı — kalite kontrol
- Mill sertifikası, TS 708 etiketi, çap ve nervür kontrolü, çekme/ eğme deneyi (numune).
- Kesme-bükme listesi projeyle uyumlu; etriye kancaları 135°; bindirme yerleri; filiz boyları; paspayı takozları; donatı temizliği (pas tabakası, yağ).
- **Kalıp-donatı teslim tutanağı** yapı denetim tarafından imzalanmadan beton dökülmez.

## 7. Şantiye denetim kontrol listesi (kooperatif kontrol mühendisi için)
1. Aplikasyon ve kot (harita mühendisi), komşu mesafeleri.
2. Kazı tabanı (zemin raporuyla uyum — farklıysa etüt kuruluşu görüşü), grobeton.
3. Temel su yalıtımı ve koruma.
4. Temel donatısı, filizler, topraklama (temel topraklaması — elektrik projesi).
5. Her kat: aks, kolon ölçü/şakul, kalıp sızdırmazlık ve iksa, donatı, tesisat boşlukları (projede olmayan kırım yasak), beton döküm ve numune.
6. Duvar: malzeme, hatıl, kapı-pencere lentoları, duvar-kolon bağlantısı.
7. Çatı: taşıyıcı, su yalıtımı, ısı yalıtımı, oluk-iniş.
8. Dış cephe: mantolama (TS 825 / BEP kalınlığı), dübel sayısı, file, köşe profilleri; yangın bariyeri (yüksek binada taş yünü kuşak).
9. Tesisat: basınç testi (su, doğalgaz), kanalizasyon eğim ve sızdırmazlık, elektrik izolasyon/topraklama ölçümü, kaçak akım rölesi.
10. Asansör: TSE/ onaylanmış kuruluş muayenesi, tescil.
11. Yangın: kaçış merdiveni, yangın kapıları (EI 60/90), duman tahliyesi, dolap/sprinkler (gereken binalarda), algılama.
12. Teslim öncesi: ayıp listesi (snag list), ölçülü çizim (as-built), garanti belgeleri, kullanım kılavuzları.

## 8. Metraj, keşif, hakediş
- Pozlar: ÇŞİDB **inşaat ve tesisat birim fiyatları** (yıllık); kooperatif ihalelerinde referans (zorunlu değil).
- Keşif özeti: kaba inşaat (%35–45), ince inşaat (%30–40), mekanik (%10–15), elektrik (%6–10), çevre-altyapı (%3–8) — orantılar projeye göre [bkz. 09].
- Hakediş: ataşman → metraj → icmal → kesintiler (stopaj, teminat kesintisi, avans mahsubu, gecikme cezası, SGK ilişik/ damga) → ödeme. Fiyat farkı formülü (endeks: TÜİK Yİ-ÜFE alt kalemleri, çimento, demir, işçilik — ör. Pn = a·İn/İo + b1·Çn/Ço + b2·Dn/Do + ...) sözleşmede açık tanımlanmalı.
- Kesin hesap ve kesin kabul: eksik/kusurlu işler tespit, teminat iadesi; kooperatifte **teknik heyet** raporu kesin maliyetin temelidir.

## 9. Mevcut binalar ve güçlendirme
- Riskli yapı tespiti: RYTEİE 2019, lisanslı kuruluş; karot, donatı tespiti (röntgen/ferroscan), rölöve; sonuç "riskli/risksiz".
- Güçlendirme: mantolama (kolon), perde ilavesi, FRP, çelik çaprazlar; ekonomik eşik — güçlendirme maliyeti yeniden yapımın %40'ını aşıyorsa genelde yeniden yapım tercih edilir (genel kabul, kural değil).

## 10. Çelik ve prefabrik (kısaca)
- Çelik yapılarda Çelik Yapıların Tasarım, Hesap ve Yapım Esasları (2018); bağlantı detayları, kaynak kontrolü (NDT), yangın koruma (boya/ kaplama).
- Prefabrik konut sistemleri: birleşim detaylarının deprem performansı, onaylı sistem; kooperatiflerde hız avantajı, ama ruhsat ve yapı denetim süreci aynı.
