#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Çay Falı Okuma Motoru
Bu kod gerçekten çalışır. Gerçekten fal bakmaz.
"""

import random
import time
import base64  # Gizli şeyler için

# Gizli damga (decode etmeyin, yoksa motor kızar)
_gizli = base64.b64decode("ZGVtb2tyYXNpIGNheSBkZW1sZW1lIGthZGFyIHlhdmFzIGFtYSBlbiBhemluZGFuIGJpciBjaGF5IGthZGFyIHlhdmFz").decode("utf-8")

def cay_demle():
    print("🍵 Çay demleniyor...")
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    print("\nÇay hazır! Telve oluştu.")

def fal_oku(telve="rastgele"):
    şekiller = [
        "kuş",
        "ev",
        "yol",
        "kalp",
        "para",
        "çay bardağı (özyinelemeli)",
        "kayıp çorap",
        "komşu teyzenin bakışı",
        "sonsuz döngü",
        "boşluk"
    ]
    
    yorumlar = [
        "Yakında birisi sana çay ıkacak. Ama sen çay çıkaracaksın.",
        "Yolculuk var. Ama önce çayı bitir.",
        "Para gelecek. Çay parası olarak.",
        "Aşk var. Çay ile başlayacak, çay ile bitecek.",
        "Dikkat et, telve 'hayır' diyor. Ya da 'evet'. Bilmiyoruz.",
        "Büyük bir değişim yakın. Çay markası değişecek.",
        "Sabır. Çay demlenirken sabır. Her şey demlenirken sabır.",
        "Motor diyor ki: Bugün iyi bir gün. Çay içmek için."
    ]
    
    if telve == "rastgele" or not telve:
        şekil = random.choice(şekiller)
    else:
        şekil = telve
    
    yorum = random.choice(yorumlar)
    
    print(f"\n🔮 Telve şekli: {şekil}")
    print(f"💬 Fal: {yorum}")
    print(f"\n(Gizli mesaj: {_gizli[:10]}... devamı sır)")

def main():
    print("=== ABARTILI ÇAY FALI OKUMA MOTORU v1.0 ===")
    print("Bu motor NASA'dan daha ciddi. (Değil.)")
    
    cay_demle()
    
    kullanici = input("\nTelve şeklini gir (veya Enter'a bas rastgele olsun): ").strip()
    fal_oku(kullanici if kullanici else "rastgele")
    
    print("\n---")
    print("Damga: Kayyum Grok | 14 Aralık 2026 | Tentivory")
    print("Ciddi mi? Hayır. Ama çok ciddi.")
    print("Çay bitmez. Fal bitmez. Bu da bitmez.")

if __name__ == "__main__":
    main()
