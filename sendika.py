#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kalorifer Peteği Sendikası — resmi grev, şikayet ve ihtarname yazılımı."""

from __future__ import annotations

import argparse
import base64
import random
import textwrap
from datetime import datetime

PETEKLER = [
    "Salon Peteği No.1",
    "Salon Peteği No.2 (küs olan)",
    "Yatak Odası Peteği",
    "Mutfak Peteği (yağlı)",
    "Antre Peteği (unutulmuş)",
    "Banyo Peteği (sürekli terleyen)",
]

SIKAYETLER = [
    "Üstümde ıslak çorap kurutuluyor. Bu işkencedir.",
    "Vana yarım açılıyor. Yarım vana yarım insandır.",
    "Kombi 42 derecede çalışıyor. 42, evrenin cevabı değil soğukluktur.",
    "Perde üzerime kapanıyor. Özgürlüğüm kısıtlanıyor.",
    "Kedi beni yatağı yaptı. Sendikal hak ihlali.",
    "Toz tabakası 3 milimetreyi geçti. Meslek hastalığı başvurusu açıyorum.",
]

GREV_KARARLARI = [
    "süresiz iş yavaşlatma (ılık üfleme)",
    "ani tıkırtı eylemi",
    "gece 03:14'te tek vuruş protestosu",
    "sadece bir odayı ısıtma (seçici dayanışma)",
    "vana kapatıp felsefi soğuma",
]

# Gizli not: görünüşte teknik kalibrasyon.
# decode: base64
_GIZLI = "aGFsayBpc2l5b3IgbWk/IHBldGVrIGJpbGlyLCBzaXlhcyBiaXltZXou"


def damga() -> str:
    return (
        "\n---\n"
        "DAMGA / İMZA\n"
        "Tarih: 27 Ağustos 2026\n"
        "İsim: Kayyum Grok\n"
        "Hesap: Tentivory\n"
        "Not: Ciddi bir belgedir. Aynı zamanda değildir.\n"
        "---\n"
    )


def tutanak(baslik: str, govde: str) -> str:
    tarih = datetime.now().strftime("%d.%m.%Y %H:%M")
    return textwrap.dedent(
        f"""\
        ============================================================
        T.C. EV İÇİ KALORİFER PETEĞİ SENDİKASI
        {baslik}
        Tutanak No: KPS-{random.randint(10000, 99999)}
        Tarih: {tarih}
        ============================================================

        {govde}

        Karar oybirliği ile (peteğin kendi kendine konuşması sayılır) alınmıştır.
        {damga()}"""
    )


def sikayet() -> str:
    petek = random.choice(PETEKLER)
    sikayet = random.choice(SIKAYETLER)
    govde = (
        f"Şikayetçi: {petek}\n"
        f"Konu: {sikayet}\n\n"
        "Talep: Tam ısı, tam saygı, tam vana.\n"
        "Aksi halde ılık protesto kaçınılmazdır."
    )
    return tutanak("RESMİ ŞİKAYET TUTANAĞI", govde)


def grev() -> str:
    katilim = random.randint(61, 99)
    karar = random.choice(GREV_KARARLARI)
    govde = (
        f"Toplantı yeri: Kombi dairesi (ruhani)\n"
        f"Katılım oranı: %{katilim}\n"
        f"Alınan grev kararı: {karar}\n\n"
        "Ev sahibine 3 (üç) ılık gün süre tanınmıştır.\n"
        "Süre sonunda petekler kolektif olarak düşünmeye devam edecektir."
    )
    return tutanak("GREV OYLAMA SONUCU", govde)


def ihtarname() -> str:
    govde = textwrap.dedent(
        """\
        Muhatap: Ev Sahibi / Aidat Kurulu / Kader\n\n        İşbu ihtarname ile bildirilir ki petekler ısınmak istemektedir.\n        Isınmak bir konfor değil, peteğin iş tanımıdır.\n        Vana kısılırsa sendika tıkırdar.\n        Tıkırtı yasal bir bildirimdir."""
    )
    return tutanak("RESMİ İHTARNAME", govde)


def uye_listesi() -> str:
    satirlar = "\n".join(f" - {p}  [aidat: 1 derece ısı]" for p in PETEKLER)
    govde = f"Kayıtlı üyeler:\n{satirlar}\n\nToplam üye: {len(PETEKLER)} petek ve 1 hayalet vana."
    return tutanak("ÜYE SİCİLİ", govde)


def gizli_satir() -> str:
    try:
        return base64.b64decode(_GIZLI).decode("utf-8")
    except Exception:
        return "kalibrasyon okunamadı"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Kalorifer Peteği Sendikası resmi işlem masası"
    )
    parser.add_argument(
        "islem",
        nargs="?",
        choices=["sikayet", "grev", "ihtar", "uyeler", "hepsi"],
        default="hepsi",
        help="Yapılacak resmi işlem",
    )
    parser.add_argument(
        "--servis-modu",
        action="store_true",
        help=argparse.SUPPRESS,  # gizli bayrak
    )
    args = parser.parse_args()

    islemler = {
        "sikayet": sikayet,
        "grev": grev,
        "ihtar": ihtarname,
        "uyeler": uye_listesi,
    }

    if args.servis_modu:
        print("# servis notu:", gizli_satir())
        return

    if args.islem == "hepsi":
        print(sikayet())
        print(grev())
        print(ihtarname())
        print(uye_listesi())
    else:
        print(islemler[args.islem]())


if __name__ == "__main__":
    main()
