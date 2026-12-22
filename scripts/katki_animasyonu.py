"""GitHub katkı takvimini nesne tespiti temalı, animasyonlu bir SVG'ye çevirir.

Bir tespit kutusu takvimin üzerinde gezer, katkı yapılan günleri sırayla
yakalar ve etiketler. Her dil için açık ve koyu temada birer dosya üretir.

Kullanım:  python scripts/katki_animasyonu.py KULLANICI_ADI
Gereksinim: Python 3.10+ ve oturumu açık GitHub CLI (gh). Ek paket gerekmez.
"""

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

CIKTI = Path(__file__).resolve().parent.parent / "assets"

# Yerleşim (piksel)
GENISLIK, YUKSEKLIK = 820, 208
SOL, UST = 48, 70
ADIM, HUCRE = 14, 11

# Zamanlama (saniye)
DURAK_SURESI = 1.2  # kutunun bir günde geçirdiği süre (yol + bekleme)
EN_UZUN_GEZINTI = 28  # çok aktif bir yılda bile döngü bundan uzun sürmez
YOL_ORANI = 0.45  # durak süresinin yolda geçen kısmı
KAPANIS = 3.5  # bütün günler yakalandıktan sonraki bekleme
EN_COK_DURAK = 40  # daha fazla aktif gün varsa kutu yalnızca öne çıkanlarda durur

SEVIYELER = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

TEMALAR = {
    "acik": {
        "zemin": "#ffffff", "cerceve": "#d1d9e0", "yazi": "#1f2328", "soluk": "#59636e",
        "kutu": "#8250df", "etiket_yazi": "#ffffff",
        "hucre": ["#eff2f5", "#aceebb", "#4ac26b", "#2da44e", "#116329"],
    },
    "koyu": {
        "zemin": "#0d1117", "cerceve": "#3d444d", "yazi": "#f0f6fc", "soluk": "#9198a1",
        "kutu": "#d2a8ff", "etiket_yazi": "#0d1117",
        "hucre": ["#1b2028", "#033a16", "#196c2e", "#2ea043", "#56d364"],
    },
}

DILLER = {
    "tr": {
        "ek": "",
        "aylar": "Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split(),
        "gunler": ("Pzt", "Çar", "Cum"),
        "baslik": "Son bir yıldaki katkılarım",
        "az_cok": ("Az", "Çok"),
        "etiket": lambda sayi, gun, ay: f"{sayi} katkı · {gun} {ay}",
        "sayac": lambda gun, katki: f"Tespit edilen: {gun} aktif gün, {katki} katkı",
    },
    "en": {
        "ek": "-en",
        "aylar": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
        "gunler": ("Mon", "Wed", "Fri"),
        "baslik": "My contributions in the last year",
        "az_cok": ("Less", "More"),
        "etiket": lambda sayi, gun, ay: f"{sayi} contribution{'s' * (sayi != 1)} · {ay} {gun}",
        "sayac": lambda gun, katki: (
            f"Detected: {gun} active day{'s' * (gun != 1)}, {katki} contribution{'s' * (katki != 1)}"
        ),
    },
}

SORGU = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}
"""


def takvimi_getir(kullanici):
    """Son bir yılın günlerini tarih sırasıyla döndürür."""
    sonuc = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={SORGU}", "-f", f"login={kullanici}"],
        capture_output=True, encoding="utf-8",
    )
    if sonuc.returncode != 0:
        sys.exit(f"GitHub verisi alınamadı: {sonuc.stderr.strip()}")
    takvim = json.loads(sonuc.stdout)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [
        {
            "tarih": date.fromisoformat(gun["date"]),
            "sayi": gun["contributionCount"],
            "seviye": SEVIYELER.index(gun["contributionLevel"]),
            "x": SOL + sutun * ADIM,
            "y": UST + gun["weekday"] * ADIM,
        }
        for sutun, hafta in enumerate(takvim["weeks"])
        for gun in hafta["contributionDays"]
    ]


def duraklari_sec(aktif):
    """Kutunun duracağı günler: hepsi ya da eşit EN_COK_DURAK dilimin en yoğun günleri."""
    if len(aktif) <= EN_COK_DURAK:
        return aktif
    sinir = [i * len(aktif) // EN_COK_DURAK for i in range(EN_COK_DURAK + 1)]
    return [max(aktif[a:b], key=lambda g: g["sayi"]) for a, b in zip(sinir, sinir[1:])]


def ay_etiketleri(gunler, aylar):
    """Ayın ilk haftasının üstüne ay adını yazar; birbirine çok yakın olanları atlar."""
    parcalar, son_x = [], -100
    for gun in gunler:
        if gun["tarih"].day <= 7 and gun["tarih"].weekday() == 6 and gun["x"] - son_x >= 3 * ADIM:
            parcalar.append(f'<text class="soluk" x="{gun["x"]}" y="{UST - 8}">{aylar[gun["tarih"].month - 1]}</text>')
            son_x = gun["x"]
    return parcalar


def svg_uret(gunler, tema, dil):
    aylar = dil["aylar"]
    aktif = [g for g in gunler if g["sayi"]]
    duraklar = duraklari_sec(aktif)
    css, govde = [], []

    adet = len(duraklar)
    sure = min(DURAK_SURESI, EN_UZUN_GEZINTI / adet) if adet else 0
    toplam = adet * sure + KAPANIS

    def yuzde(saniye):
        return f"{100 * saniye / toplam:.2f}%"

    varis = [(i + YOL_ORANI) * sure for i in range(adet)]
    ayrilis = [(i + 1) * sure for i in range(adet)]
    son = toplam - 0.4  # kutu ve iz bu anda kaybolur, döngü başa sarar

    def goster(ad, bas, bit):
        """Bir öğeyi yalnızca [bas, bit) aralığında görünür yapan animasyon."""
        kareler = f"{yuzde(bas)}{{opacity:1}}{yuzde(bit)}{{opacity:0}}"
        ilk = "" if bas == 0 else "0%{opacity:0}"
        css.append(f"@keyframes {ad}{{{ilk}{kareler}100%{{opacity:0}}}}.{ad}{{animation:{ad} {toplam:.2f}s step-end infinite}}")

    # Başlık, gün adları ve ay adları
    ilk_gun, son_gun = gunler[0]["tarih"], gunler[-1]["tarih"]
    donem = " – ".join(f"{aylar[t.month - 1]} {t.year}" for t in (ilk_gun, son_gun))
    govde.append(f'<text class="baslik" x="24" y="32">{dil["baslik"]}</text>')
    govde.append(f'<text class="soluk" x="{GENISLIK - 24}" y="32" text-anchor="end">{donem}</text>')
    for satir, ad in zip((1, 3, 5), dil["gunler"]):
        govde.append(f'<text class="soluk" x="{SOL - 8}" y="{UST + satir * ADIM + 9}" text-anchor="end">{ad}</text>')
    govde += ay_etiketleri(gunler, aylar)

    # Hücreler: aktif günler, kutu onlara ulaşana kadar boş görünür
    bos = tema["hucre"][0]
    yanma_anlari = {}
    for gun in gunler:
        sinif = ""
        if gun["sayi"]:
            sira = next((i for i, d in enumerate(duraklar) if d["tarih"] >= gun["tarih"]), adet - 1)
            yanma_anlari.setdefault(sira, []).append(gun)
            sinif = f' class="h{sira}" style="--renk:{tema["hucre"][gun["seviye"]]}"'
        govde.append(
            f'<rect{sinif} x="{gun["x"]}" y="{gun["y"]}" width="{HUCRE}" height="{HUCRE}" rx="2" '
            f'fill="{tema["hucre"][gun["seviye"]]}"/>'
        )
    for sira in yanma_anlari:
        css.append(
            f"@keyframes h{sira}{{0%,{yuzde(varis[sira])}{{fill:{bos}}}"
            f"{yuzde(varis[sira] + 0.15)},{yuzde(son)}{{fill:var(--renk)}}100%{{fill:{bos}}}}}"
            f".h{sira}{{animation:h{sira} {toplam:.2f}s linear infinite}}"
        )

    if adet:
        merkez = [(d["x"] + HUCRE / 2, d["y"] + HUCRE / 2) for d in duraklar]
        baslangic = (SOL + HUCRE / 2, UST + 3 * ADIM + HUCRE / 2)

        # Takip izi: kutunun geçtiği yol, kutuyla aynı anda çizilir
        noktalar = [baslangic, *merkez]
        uzunluk = [0.0]
        for (x1, y1), (x2, y2) in zip(noktalar, noktalar[1:]):
            uzunluk.append(uzunluk[-1] + ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5)
        tam = uzunluk[-1] or 1
        iz = [f"0%{{stroke-dashoffset:{tam:.1f};opacity:.7}}"]
        yol = [f"0%{{transform:translate({baslangic[0]}px,{baslangic[1]}px)}}"]
        kilit = ["0%{transform:scale(1.9)}"]
        for i, (x, y) in enumerate(merkez):
            for an in (varis[i], ayrilis[i]):
                iz.append(f"{yuzde(an)}{{stroke-dashoffset:{tam - uzunluk[i + 1]:.1f}}}")
                yol.append(f"{yuzde(an)}{{transform:translate({x}px,{y}px)}}")
            kilit.append(f"{yuzde(varis[i])}{{transform:scale(1.9)}}")
            kilit.append(f"{yuzde(varis[i] + 0.18 * sure)},{yuzde(ayrilis[i] - 0.05 * sure)}{{transform:scale(1)}}")
        son_x, son_y = merkez[-1]
        iz.append(f"{yuzde(ayrilis[-1] + 0.6)},100%{{stroke-dashoffset:0;opacity:0}}")
        yol.append(f"100%{{transform:translate({son_x}px,{son_y}px)}}")
        kilit.append("100%{transform:scale(1)}")
        css.append(f"@keyframes iz{{{''.join(iz)}}}.iz{{animation:iz {toplam:.2f}s ease-in-out infinite}}")
        css.append(f"@keyframes yol{{{''.join(yol)}}}.yol{{animation:yol {toplam:.2f}s ease-in-out infinite}}")
        css.append(f"@keyframes kilit{{{''.join(kilit)}}}.kilit{{animation:kilit {toplam:.2f}s ease-out infinite}}")
        goster("kutu", 0, son)

        cizgi = " ".join(f"{x},{y}" for x, y in noktalar)
        govde.append(f'<polyline class="iz" points="{cizgi}" stroke-dasharray="{tam:.1f}" opacity="0"/>')
        govde.append(
            '<g class="kutu" opacity="0"><g class="yol"><path class="kilit" '
            'd="M-11-5V-11H-5M5-11H11V-5M11 5V11H5M-5 11H-11V5"/></g></g>'
        )

        # Etiketler: "23 katkı · 12 Ara"
        for i, d in enumerate(duraklar):
            yazi = dil["etiket"](d["sayi"], d["tarih"].day, aylar[d["tarih"].month - 1])
            en = len(yazi) * 6.35 + 14
            x = min(max(merkez[i][0] - 12, 12), GENISLIK - 12 - en)
            y = merkez[i][1] - 34
            goster(f"e{i}", varis[i], ayrilis[i] if i < adet - 1 else son)
            govde.append(
                f'<g class="e{i}" opacity="0"><rect x="{x:.1f}" y="{y}" width="{en:.1f}" height="19" rx="4" '
                f'fill="{tema["kutu"]}"/><text class="etiket" x="{x + en / 2:.1f}" y="{y + 13.5}">{yazi}</text></g>'
            )

    # Alt satır: sayaç ve renk açıklaması
    alt = UST + 7 * ADIM + 22
    sayac = [(0, 0)]
    for i, d in enumerate(duraklar):
        gorulen = [g for g in aktif if g["tarih"] <= d["tarih"] or i == adet - 1]
        sayac.append((len(gorulen), sum(g["sayi"] for g in gorulen)))
    for i, (gun_sayisi, katki) in enumerate(sayac):
        son_mu = i == len(sayac) - 1
        if adet:
            bas = 0 if i == 0 else varis[i - 1]
            goster(f"s{i}", bas, toplam if son_mu else varis[i])
        govde.append(
            f'<text class="s{i} sayac" x="{SOL}" y="{alt}" opacity="{int(son_mu)}">'
            f'{dil["sayac"](gun_sayisi, katki)}</text>'
        )
    sag = SOL + 53 * ADIM - (ADIM - HUCRE)
    az, cok = dil["az_cok"]
    govde.append(f'<text class="soluk" x="{sag}" y="{alt}" text-anchor="end">{cok}</text>')
    for i, renk in enumerate(tema["hucre"]):
        govde.append(f'<rect x="{sag - 34 - (5 - i) * ADIM + 3}" y="{alt - 9.5}" width="{HUCRE}" height="{HUCRE}" rx="2" fill="{renk}"/>')
    govde.append(f'<text class="soluk" x="{sag - 38 - 5 * ADIM}" y="{alt}" text-anchor="end">{az}</text>')

    yazi_tipi = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
    stil = (
        f"text{{font:11px {yazi_tipi};fill:{tema['yazi']}}}"
        f".baslik{{font-size:14px;font-weight:600}}.soluk{{fill:{tema['soluk']}}}.sayac{{font-size:12px}}"
        f".etiket{{font:600 10.5px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;"
        f"fill:{tema['etiket_yazi']};text-anchor:middle}}"
        f".kilit,.iz{{fill:none;stroke:{tema['kutu']};stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}"
        f".iz{{stroke-width:1.5}}"
        + "".join(css)
        + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {GENISLIK} {YUKSEKLIK}" width="{GENISLIK}" '
        f'height="{YUKSEKLIK}" role="img"><title>{dil["baslik"]}</title><style>{stil}</style>'
        f'<rect x=".5" y=".5" width="{GENISLIK - 1}" height="{YUKSEKLIK - 1}" rx="8" fill="{tema["zemin"]}" '
        f'stroke="{tema["cerceve"]}"/>{"".join(govde)}</svg>\n'
    )


def main():
    if len(sys.argv) != 2:
        sys.exit("Kullanım: python scripts/katki_animasyonu.py KULLANICI_ADI")
    gunler = takvimi_getir(sys.argv[1])
    CIKTI.mkdir(exist_ok=True)
    for dil in DILLER.values():
        for ad, tema in TEMALAR.items():
            dosya = CIKTI / f"katki-{ad}{dil['ek']}.svg"
            dosya.write_text(svg_uret(gunler, tema, dil), encoding="utf-8", newline="\n")
    print(f"{sum(1 for g in gunler if g['sayi'])} aktif gün, {sum(g['sayi'] for g in gunler)} katkı işlendi.")


if __name__ == "__main__":
    main()
