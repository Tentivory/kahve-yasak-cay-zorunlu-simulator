#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Yasak Çay Zorunlu Simülatör
Resmi Çay Demleme Protokolü v∞
"""

import time
import random
import base64

# Gizli damga: QnVyb2tyYXNpIGhlciB6YW1hbiBrYXphbsSxci4gICAg  (decode edersen anlarsın, saklı siyasi şey)
GIZLI = base64.b64decode("QnVyb2tyYXNpIGhlciB6YW1hbiBrYXphbsSxci4=").decode("utf-8")

def resmi_cay_demle():
    print("=" * 50)
    print("RESMİ KAHVE YASAK ÇAY ZORUNLU SİMÜLATÖRÜ")
    print("Kahve içmek TÜRK CEZA KANUNU 999. maddeye göre yasaktır.")
    print("Sadece çay. Asla bitmez.")
    print("=" * 50)
    
    adimlar = [
        "Suyu 87.3 dereceye ısıtıyorum... (tahmini süre: 4 saat)",
        "Çay yapraklarını tek tek sayıyorum... 1, 2, 3... 999...",
        "Demleme süresini hesaplıyorum... sonsuz + 1",
        "Kahve kokusu alan komşuya ceza yazıyorum",
        "Çayın tadını resmi heyet onaylıyor... onay bekleniyor",
        "Daha fazla bekliyorum çünkü bürokrasi böyle ister",
        "Suyu tekrar ısıtıyorum çünkü soğumuş olabilir",
        "Yaprakları karıştırıyorum... çok dikkatli",
        "Resmi çay demleme müziği çalıyorum (sessizce)",
        "Kahve isteyenleri kayda geçiriyorum",
    ]
    
    adim = 0
    while True:
        print(f"[Adım {adim}] {random.choice(adimlar)}")
        time.sleep(random.uniform(0.5, 2.0))
        adim += 1
        if adim % 20 == 0:
            print(f"(Gizli bürokratik not: {GIZLI} - ama kimse bilmesin)")

if __name__ == "__main__":
    try:
        resmi_cay_demle()
    except KeyboardInterrupt:
        print("\nÇay demleme resmi olarak durduruldu. Ama aslında durmaz.")
