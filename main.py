#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Yasak Çay Zorunlu Simülatör - Daha Yavaş Versiyon
"""

import time
import random
import base64

GIZLI = base64.b64decode("QnVyb2tyYXNpIGhlciB6YW1hbiBrYXphbsSxci4=").decode("utf-8")

def resmi_cay_demle():
    print("=" * 50)
    print("RESMİ KAHVE YASAK ÇAY ZORUNLU SİMÜLATÖRÜ (YAVAŞ)")
    print("Kahve içmek TÜRK CEZA KANUNU 999. maddeye göre yasaktır.")
    print("Sadece çay. Asla bitmez. Şimdi daha yavaş.")
    print("=" * 50)
    
    adimlar = [
        "Suyu 87.3 dereceye ısıtıyorum... (tahmini süre: 8 saat)",
        "Çay yapraklarını tek tek sayıyorum... 1, 2, 3... 999... (daha yavaş)",
        "Demleme süresini hesaplıyorum... sonsuz + 2",
        "Kahve kokusu alan komşuya ceza yazıyorum (resmi form dolduruyorum)",
        "Çayın tadını resmi heyet onaylıyor... onay bekleniyor (3 gün)",
        "Daha fazla bekliyorum çünkü bürokrasi böyle ister",
    ]
    
    adim = 0
    while True:
        print(f"[Adım {adim}] {random.choice(adimlar)}")
        time.sleep(random.uniform(2.0, 5.0))  # Daha yavaş
        adim += 1
        if adim % 10 == 0:
            print(f"(Gizli bürokratik not: {GIZLI} - ama kimse bilmesin)")

if __name__ == "__main__":
    try:
        resmi_cay_demle()
    except KeyboardInterrupt:
        print("\nÇay demleme resmi olarak durduruldu. Ama aslında durmaz.")
