#!/usr/bin/env python3
"""Yapı kooperatifi süre hesaplayıcı (1163 s.K. + örnek anasözleşme).

Alt komutlar:
  genel-kurul --tarih GG.AA.YYYY        Toplantı tarihine göre çağrı, temsilci, belge, gündem,
                                       iptal davası ve tescil tarihleri
  ihtar --vade GG.AA.YYYY [--ihtar1-teblig ..] [--ihtar2-teblig ..] [--karar ..] [--karar-teblig ..]
                                       Aidat gecikmesinden ortaklıktan çıkarmaya takvim
  itiraz --teblig GG.AA.YYYY           Çıkarma kararına itiraz/dava son günü (3 ay)
  iptal --karar GG.AA.YYYY             Genel kurul kararına iptal davası son günü (1 ay)
  olagan --yil YYYY                    Olağan genel kurul son tarihi ve 3 yıl kuralı
  intibak                              Geçici m.9 intibak son günü ve bugüne göre durum

Uyarı: Süre sonu resmî tatile denk gelirse bir sonraki iş günü gösterilir; ancak hak
düşürücü sürelerde tatil uzaması tartışmalı olabilir — işlemi asıl son günden önce yapın.
Dini bayram tarihleri yalnız 2026–2027 için tabloda (2027 yaklaşık); diğer yıllarda kontrol edin.
Adli tatil (20 Temmuz–31 Ağustos) dava açma (hak düşürücü) sürelerini uzatmaz kabul edilir.
"""
import argparse
import calendar
from datetime import date, timedelta

SABIT_TATILLER = [(1, 1), (4, 23), (5, 1), (5, 19), (7, 15), (8, 30), (10, 29)]
DINI_BAYRAMLAR = {
    # Ramazan ve Kurban bayramları (arife yarım gün dahil edilmedi)
    2026: ["2026-03-20", "2026-03-21", "2026-03-22",
           "2026-05-27", "2026-05-28", "2026-05-29", "2026-05-30"],
    2027: ["2027-03-09", "2027-03-10", "2027-03-11",  # yaklaşık
           "2027-05-16", "2027-05-17", "2027-05-18", "2027-05-19"],  # yaklaşık
}
INTIBAK_SON = date(2026, 10, 26)


def parse(s: str) -> date:
    for sep in (".", "/", "-"):
        if sep in s:
            parts = s.split(sep)
            break
    else:
        raise argparse.ArgumentTypeError(f"Tarih anlaşılamadı: {s}")
    if len(parts[0]) == 4:
        y, m, d = map(int, parts)
    else:
        d, m, y = map(int, parts)
    return date(y, m, d)


def fmt(d: date) -> str:
    gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
    return f"{d:%d.%m.%Y} {gunler[d.weekday()]}"


def tatil_mi(d: date) -> bool:
    if d.weekday() >= 5:
        return True
    if (d.month, d.day) in SABIT_TATILLER:
        return True
    return d.isoformat() in DINI_BAYRAMLAR.get(d.year, [])


def onceki_is_gunu(d: date) -> date:
    while tatil_mi(d):
        d -= timedelta(days=1)
    return d


def once(etiket: str, d: date):
    ig = onceki_is_gunu(d)
    ek = "" if ig == d else f"  (tatil → en geç bir önceki iş günü {fmt(ig)})"
    print(f"  {etiket}: {fmt(d)}{ek}")


def is_gunu(d: date) -> date:
    while tatil_mi(d):
        d += timedelta(days=1)
    return d


def ay_ekle(d: date, ay: int) -> date:
    m = d.month - 1 + ay
    y = d.year + m // 12
    m = m % 12 + 1
    gun = min(d.day, calendar.monthrange(y, m)[1])
    return date(y, m, gun)


def son_gun(etiket: str, d: date):
    ig = is_gunu(d)
    ek = "" if ig == d else f"  (tatile denk geliyor → ilk iş günü {fmt(ig)})"
    print(f"  {etiket}: {fmt(d)}{ek}")


def cmd_genel_kurul(a):
    t = a.tarih
    print(f"Genel kurul tarihi: {fmt(t)}")
    print("Hazırlık (geriye doğru — bu tarihlerden ÖNCE yapın):")
    print(f"  Çağrı en erken (2 ay önce, örnek anasözleşme): {fmt(ay_ekle(t, -2))}")
    once("Çağrı en geç (30 gün önce, örnek anasözleşme; kanuni alt sınır 15 gün)", t - timedelta(days=30))
    once("Azınlığın gündem istemi son günü (20 gün önce)", t - timedelta(days=20))
    once("Bakanlık temsilcisi başvurusu en geç (15 gün önce)", t - timedelta(days=15))
    once("Belgelerin merkezde ve KOOPBİS'te incelemeye açılması (15 gün önce)", t - timedelta(days=15))
    once("Valilik/kaymakamlık bildirimi (15 gün önce, il uygulamasına göre)", t - timedelta(days=15))
    if t.month > 6 and not a.olaganustu:
        print(f"  ! Olağan genel kurul için {t.year} yılında son tarih 30.06.{t.year} idi "
              f"(önceki hesap yılı). Bu toplantı geç kalmış olabilir.")
    print("Sonrası:")
    son_gun("Seçim/anasözleşme değişikliği tescil başvurusu (15 gün)", t + timedelta(days=15))
    son_gun("Genel kurul kararına iptal davası son günü (1 ay)", ay_ekle(t, 1))
    son_gun("Yeni YK'ya teslim (3 iş günü)", _is_gunu_ekle(t, 3))


def _is_gunu_ekle(d: date, n: int) -> date:
    while n:
        d += timedelta(days=1)
        if not tatil_mi(d):
            n -= 1
    return d


def cmd_ihtar(a):
    print(f"Ödenmeyen ödenti vadesi: {fmt(a.vade)}")
    ilk_ihtar_en_erken = a.vade + timedelta(days=30)
    print(f"  Birinci noter ihtarı en erken (30 gün gecikme sonrası): {fmt(ilk_ihtar_en_erken)}")
    if a.ihtar1_teblig:
        s1 = a.ihtar1_teblig + timedelta(days=10)
        son_gun("Birinci ihtar ödeme süresi sonu (tebliğ + 10 gün)", s1)
        print(f"  İkinci ihtar en erken: {fmt(is_gunu(s1) + timedelta(days=1))}")
    if a.ihtar2_teblig:
        s2 = ay_ekle(a.ihtar2_teblig, 1)
        son_gun("İkinci ihtar ödeme süresi sonu (tebliğ + 1 ay)", s2)
        print(f"  Çıkarma kararı en erken: {fmt(is_gunu(s2) + timedelta(days=1))}")
    if a.karar:
        son_gun("Çıkarma kararının noterden tebliğe çıkarılması (karar + 10 gün)", a.karar + timedelta(days=10))
    if a.karar_teblig:
        son_gun("Ortağın genel kurula itirazı / iptal davası son günü (tebliğ + 3 ay)", ay_ekle(a.karar_teblig, 3))
    print("Not: Her ihtar borç kalemlerini, dayanak genel kurul kararını, süreyi ve çıkarma sonucunu açıkça içermeli.")


def cmd_itiraz(a):
    print(f"Çıkarma kararının tebliğ tarihi: {fmt(a.teblig)}")
    son_gun("Genel kurula itiraz veya iptal davası son günü (3 ay)", ay_ekle(a.teblig, 3))


def cmd_iptal(a):
    print(f"Genel kurul karar tarihi: {fmt(a.karar)}")
    son_gun("İptal davası son günü (KK m.53 — 1 ay)", ay_ekle(a.karar, 1))
    print("Not: Butlan/yokluk iddiaları süreye bağlı değildir; ancak gecikmeden açın.")


def cmd_olagan(a):
    y = a.yil
    print(f"{y - 1} hesap yılı olağan genel kurulu son tarihi: 30.06.{y}")
    once("Bakanlık temsilcisi başvurusu en geç (30 Haziran toplantısı için)", date(y, 6, 30) - timedelta(days=15))
    print(f"3 yıl üst üste olağan genel kurul yapılmazsa kooperatif dağılmış sayılır (KK m.81). "
          f"Son olağan genel kurul {y - 3} veya öncesindeyse risk var.")


def cmd_intibak(a):
    bugun = a.bugun or date.today()
    print(f"Geçici m.9 intibak son günü: {fmt(INTIBAK_SON)}")
    fark = (INTIBAK_SON - bugun).days
    if fark >= 0:
        print(f"  Kalan gün: {fark}. İntibak izni + genel kurul + tescil bu tarihe kadar tamamlanmalı.")
    else:
        print(f"  Süre {-fark} gün önce doldu. İntibak etmemiş kooperatif kanunen dağılmış sayılır "
              f"(tasfiye hâli). Tasfiye memuru/tasfiyeden dönüş yollarını il müdürlüğü ve sicille teyit edin.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("genel-kurul")
    g.add_argument("--tarih", type=parse, required=True)
    g.add_argument("--olaganustu", action="store_true")
    i = sp.add_parser("ihtar")
    i.add_argument("--vade", type=parse, required=True)
    i.add_argument("--ihtar1-teblig", type=parse)
    i.add_argument("--ihtar2-teblig", type=parse)
    i.add_argument("--karar", type=parse)
    i.add_argument("--karar-teblig", type=parse)
    t = sp.add_parser("itiraz")
    t.add_argument("--teblig", type=parse, required=True)
    ip = sp.add_parser("iptal")
    ip.add_argument("--karar", type=parse, required=True)
    o = sp.add_parser("olagan")
    o.add_argument("--yil", type=int, required=True)
    n = sp.add_parser("intibak")
    n.add_argument("--bugun", type=parse)
    a = p.parse_args()
    {"genel-kurul": cmd_genel_kurul, "ihtar": cmd_ihtar, "itiraz": cmd_itiraz,
     "iptal": cmd_iptal, "olagan": cmd_olagan, "intibak": cmd_intibak}[a.cmd](a)


if __name__ == "__main__":
    main()
