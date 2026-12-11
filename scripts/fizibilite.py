#!/usr/bin/env python3
"""Yapı kooperatifi / konut projesi ön fizibilite hesabı.

İmar parametrelerinden inşaat alanı, daire sayısı, otopark ihtiyacı, maliyet ve
ortak başı aidat planı üretir. Tüm oranlar varsayımdır; çıktıdaki "Varsayımlar"
bölümü kullanıcıya gösterilmelidir.

Örnek:
  python3 fizibilite.py --parsel 2400 --kaks 1.5 --taks 0.30 --kat 5 \
      --daire-brut 125 --arsa 30000000 --ay 30 --enflasyon 2.0
"""
import argparse
import json
import math

# ÇŞİDB 2026 Yapı Yaklaşık Birim Maliyetleri (RG 03.02.2026), TL/m², KDV hariç
BIRIM_2026 = {
    "I-A": 2600, "I-B": 3900, "I-C": 4200, "I-D": 4800,
    "II-A": 8100, "II-B": 12500, "II-C": 15100,
    "III-A": 19800, "III-B": 21050, "III-C": 23400,
    "IV-A": 26450, "IV-B": 33900, "IV-C": 40500,
    "V-A": 42350, "V-B": 43850, "V-C": 48750, "V-D": 53500, "V-E": 103500,
}


def konut_sinifi(kat: int, yapi_yuksekligi: float) -> str:
    """Apartman tipi konut için 2026 tebliğindeki sınıf eşikleri."""
    if kat <= 3:
        return "III-A"
    if yapi_yuksekligi <= 21.50:
        return "III-B"
    if yapi_yuksekligi <= 30.50:
        return "III-C"
    if yapi_yuksekligi <= 51.50:
        return "IV-A"
    return "IV-B"


def otopark_orani(daire_brut: float) -> float:
    """Daire başına otopark (Otopark Yönetmeliği 2021 sonrası tipik eşikler —
    belediye yönetmeliği/plan notu daha fazlasını isteyebilir)."""
    if daire_brut < 80:
        return 1 / 3
    if daire_brut < 120:
        return 1 / 2
    if daire_brut <= 180:
        return 1.0
    return 2.0


def hesapla(a):
    emsal_alani = a.parsel * a.kaks
    taban_alani_max = a.parsel * a.taks
    taban_gereken = emsal_alani / a.kat
    taban_uyari = taban_gereken > taban_alani_max + 1e-9

    yapi_yuksekligi = a.kat * a.kat_yuksekligi + a.bodrum * a.kat_yuksekligi
    sinif = a.sinif or konut_sinifi(a.kat, a.kat * a.kat_yuksekligi)
    resmi_birim = a.birim_maliyet or BIRIM_2026[sinif]
    piyasa_birim = resmi_birim * a.piyasa_carpani

    ticari_alan = emsal_alani * a.ticari_pay
    konut_emsal = emsal_alani - ticari_alan
    # Dağıtılabilir brüt (ortak alan payı dahil satış brütü) ≈ emsal × katsayı
    dagitilabilir_konut = konut_emsal * a.dagitilabilir_katsayi
    daire_sayisi = math.floor(dagitilabilir_konut / a.daire_brut)

    otopark_adet = math.ceil(daire_sayisi * otopark_orani(a.daire_brut)
                             + (ticari_alan / a.ticari_otopark_m2 if ticari_alan else 0))
    otopark_alani = otopark_adet * a.otopark_m2_arac
    bodrum_taban = a.bodrum_taban if a.bodrum_taban else taban_alani_max
    bodrum_alani = a.bodrum * bodrum_taban
    bodrum_alani_gereken = otopark_alani
    if a.bodrum:
        otopark_sigiyor = bodrum_alani >= bodrum_alani_gereken
    else:
        otopark_sigiyor = None

    emsal_disi = emsal_alani * a.emsal_disi_oran
    toplam_insaat = emsal_alani + emsal_disi + max(bodrum_alani, 0)

    insaat_bedeli = toplam_insaat * piyasa_birim
    resmi_yaklasik_maliyet = toplam_insaat * resmi_birim
    yapi_denetim = resmi_yaklasik_maliyet * a.yapi_denetim_orani
    yumusak = insaat_bedeli * a.yumusak_oran
    beklenmeyen = (insaat_bedeli + yumusak) * a.beklenmeyen_oran
    toplam_bugun = a.arsa + insaat_bedeli + yapi_denetim + yumusak + beklenmeyen
    ticari_gelir = ticari_alan * a.ticari_satis_m2 if a.ticari_satis_m2 else 0
    net_ortaklara = toplam_bugun - ticari_gelir

    ortak = a.ortak or daire_sayisi
    ortak_basi_bugun = net_ortaklara / ortak if ortak else float("nan")

    # Enflasyon: arsa peşin (t=0), geri kalan harcama ay boyunca eşit dağılır.
    i = a.enflasyon / 100.0
    harcama_reel = net_ortaklara - a.arsa
    aylik_reel = harcama_reel / a.ay
    nominal_toplam = a.arsa + sum(aylik_reel * (1 + i) ** t for t in range(1, a.ay + 1))
    nominal_ortak_basi = nominal_toplam / ortak

    pesinat = ortak_basi_bugun * a.pesinat_orani
    # Endeksli aidat: bugünkü TL ile sabit, her ay enflasyonla artar
    endeksli_ilk_aidat = (ortak_basi_bugun - pesinat) / a.ay
    endeksli_son_aidat = endeksli_ilk_aidat * (1 + i) ** a.ay
    # Sabit nominal aidat: nominal toplamı karşılayan düz taksit
    sabit_nominal_aidat = (nominal_ortak_basi - pesinat) / a.ay

    return {
        "imar": {
            "net_parsel_m2": a.parsel, "KAKS": a.kaks, "TAKS": a.taks, "kat": a.kat,
            "emsal_alani_m2": round(emsal_alani), "izinli_taban_m2": round(taban_alani_max),
            "kat_basina_gereken_taban_m2": round(taban_gereken),
            "uyari_taban_yetersiz": taban_uyari,
            "tahmini_yapi_yuksekligi_m": round(yapi_yuksekligi, 1),
        },
        "alanlar": {
            "emsal_disi_m2": round(emsal_disi), "bodrum_m2": round(bodrum_alani),
            "toplam_brut_insaat_m2": round(toplam_insaat),
            "ticari_emsal_m2": round(ticari_alan),
            "dagitilabilir_konut_m2": round(dagitilabilir_konut),
            "daire_sayisi": daire_sayisi,
        },
        "otopark": {
            "gereken_adet": otopark_adet, "gereken_alan_m2": round(otopark_alani),
            "bodrumda_sigiyor": otopark_sigiyor,
        },
        "maliyet_bugun_TL": {
            "yapi_sinifi": sinif, "resmi_birim_TL_m2": resmi_birim,
            "piyasa_birim_TL_m2": round(piyasa_birim),
            "arsa": round(a.arsa), "insaat": round(insaat_bedeli),
            "yapi_denetim": round(yapi_denetim), "yumusak_maliyetler": round(yumusak),
            "beklenmeyen": round(beklenmeyen), "ticari_satis_geliri": round(ticari_gelir),
            "ortaklara_dusen_toplam": round(net_ortaklara),
            "ortak_sayisi": ortak, "ortak_basi": round(ortak_basi_bugun),
            "daire_basi_m2_maliyet": round(ortak_basi_bugun / a.daire_brut),
        },
        "aidat_plani": {
            "sure_ay": a.ay, "aylik_enflasyon_%": a.enflasyon,
            "pesinat": round(pesinat),
            "endeksli_aidat_ilk_ay": round(endeksli_ilk_aidat),
            "endeksli_aidat_son_ay": round(endeksli_son_aidat),
            "sabit_nominal_aidat": round(sabit_nominal_aidat),
            "nominal_ortak_basi_toplam": round(nominal_ortak_basi),
        },
        "varsayimlar": {
            "kat_yuksekligi_m": a.kat_yuksekligi, "emsal_disi_oran": a.emsal_disi_oran,
            "dagitilabilir_katsayi": a.dagitilabilir_katsayi,
            "piyasa_carpani": a.piyasa_carpani, "yumusak_oran": a.yumusak_oran,
            "beklenmeyen_oran": a.beklenmeyen_oran,
            "yapi_denetim_orani": a.yapi_denetim_orani,
            "otopark_m2_arac": a.otopark_m2_arac, "pesinat_orani": a.pesinat_orani,
            "not": "Harcamalar ay boyunca eşit dağıtıldı; arsa peşin. Otopark oranı "
                   "Otopark Yönetmeliği tipik eşiklerine göre; plan notu/belediye "
                   "yönetmeliği farklı olabilir. Resmî birim maliyet piyasa maliyeti değildir.",
        },
    }


def tl(x):
    return f"{x:,.0f}".replace(",", ".")


SAYI_DISI = {"ortak_sayisi", "sure_ay", "aylik_enflasyon_%", "yapi_sinifi"}


def goster(k, v):
    if isinstance(v, bool) or v is None or k in SAYI_DISI or not isinstance(v, (int, float)):
        return v
    return tl(v)


def yazdir(r):
    print("=== İMAR ===")
    for k, v in r["imar"].items():
        print(f"  {k}: {v}")
    if r["otopark"]["bodrumda_sigiyor"] is False:
        print("  ! UYARI (otopark): Gereken otopark alanı bodrum alanını aşıyor — bodrum sayısını/alanını artırın "
              "veya açık otopark/otopark bedeli seçeneğini değerlendirin.")
    if r["imar"]["uyari_taban_yetersiz"]:
        print("  ! UYARI: Bu kat adedinde emsal, izinli taban alanına sığmıyor — kat adedi/Hmax kontrol edin.")
    print("=== ALANLAR ===")
    for k, v in r["alanlar"].items():
        print(f"  {k}: {v}")
    print("=== OTOPARK ===")
    for k, v in r["otopark"].items():
        print(f"  {k}: {v}")
    print("=== MALİYET (bugünkü TL, KDV hariç) ===")
    for k, v in r["maliyet_bugun_TL"].items():
        print(f"  {k}: {goster(k, v)}")
    print("=== AİDAT PLANI ===")
    for k, v in r["aidat_plani"].items():
        print(f"  {k}: {goster(k, v)}")
    print("=== VARSAYIMLAR ===")
    for k, v in r["varsayimlar"].items():
        print(f"  {k}: {v}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--parsel", type=float, required=True, help="Net parsel alanı m² (DOP sonrası)")
    p.add_argument("--kaks", type=float, required=True, help="KAKS / emsal")
    p.add_argument("--taks", type=float, default=0.40, help="TAKS (planda yoksa ayrık nizamda 0.40)")
    p.add_argument("--kat", type=int, required=True, help="Zemin üstü kat adedi")
    p.add_argument("--bodrum", type=int, default=1, help="Bodrum kat sayısı (otopark/depo)")
    p.add_argument("--bodrum-taban", type=float,
                   help="Bir bodrum katın alanı m² (vermezsen izinli taban alanı; bodrum bahçe altına taşabiliyorsa büyüt)")
    p.add_argument("--kat-yuksekligi", type=float, default=3.0)
    p.add_argument("--daire-brut", type=float, required=True, help="Ortalama daire brüt (ortak alan payı dahil) m²")
    p.add_argument("--ticari-pay", type=float, default=0.0, help="Emsalin ticari kısmı (0-1)")
    p.add_argument("--ticari-satis-m2", type=float, default=0.0, help="Ticari alan satış değeri TL/m² (gelir)")
    p.add_argument("--ticari-otopark-m2", type=float, default=40.0, help="Ticaride kaç m²'ye 1 otopark")
    p.add_argument("--emsal-disi-oran", type=float, default=0.25)
    p.add_argument("--dagitilabilir-katsayi", type=float, default=1.08,
                   help="Dağıtılabilir konut brütü / konut emsal alanı")
    p.add_argument("--otopark-m2-arac", type=float, default=27.5, help="Araç başı otopark alanı (manevra dahil)")
    p.add_argument("--sinif", choices=sorted(BIRIM_2026), help="Yapı sınıfı (vermezsen kat/yükseklikten seçilir)")
    p.add_argument("--birim-maliyet", type=float, help="Resmî birim maliyet yerine elle TL/m²")
    p.add_argument("--piyasa-carpani", type=float, default=1.35, help="Piyasa maliyeti / resmî birim maliyet")
    p.add_argument("--yumusak-oran", type=float, default=0.09,
                   help="Proje, harç, etüt, bağlantı, kooperatif genel gideri (inşaat bedelinin oranı)")
    p.add_argument("--beklenmeyen-oran", type=float, default=0.07)
    p.add_argument("--yapi-denetim-orani", type=float, default=0.025, help="%1,75–%3,50 aralığı")
    p.add_argument("--arsa", type=float, default=0.0, help="Arsa bedeli + alım masrafları TL")
    p.add_argument("--ortak", type=int, help="Ortak sayısı (vermezsen daire sayısı)")
    p.add_argument("--ay", type=int, default=30, help="Aidat/inşaat süresi (ay)")
    p.add_argument("--enflasyon", type=float, default=2.0, help="Aylık inşaat maliyeti artışı %")
    p.add_argument("--pesinat-orani", type=float, default=0.15, help="Ortak başı maliyetin peşin kısmı")
    p.add_argument("--json", action="store_true", help="JSON çıktı")
    a = p.parse_args()
    if a.kat <= 0 or a.parsel <= 0 or a.daire_brut <= 0 or a.ay <= 0:
        p.error("parsel, kat, daire-brut ve ay pozitif olmalı")
    r = hesapla(a)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        yazdir(r)


if __name__ == "__main__":
    main()
