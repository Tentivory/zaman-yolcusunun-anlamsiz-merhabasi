#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zaman Yolcusunun Anlamsız Merhabası
===================================
Bu program, 3025 yılından gelen bir zaman yolcusunun
dünyaya bıraktığı en önemli mesajı taşır.
Mesaj o kadar önemli ki, program kendisini her çalıştırışında
biraz daha bekletir. Çünkü gelecek aceleyi sevmez.
"""

import time
import random

def zaman_yolcusu_mesaji():
    mesajlar = [
        "Merhaba, ben 3025'ten geliyorum.",
        "Size çok önemli bir şey söyleyecektim ama unuttum.",
        "Bekleyin, zaman makinesi ısınıyor...",
        "Aslında gelecekte her şey çok sakin.",
        "Kedi ölü mü diri mi diye sormayın, kedi yok.",
        "Bu mesajı okuduğunuz için teşekkürler, geri döneceğim.",
        "Unutmadan: Gelecekte en değerli şey zaman. O yüzden bekleyin."
    ]
    
    print("=== ZAMAN YOLCUSU BAĞLANTI KURUYOR ===")
    for i, mesaj in enumerate(mesajlar):
        bekleme = (i + 1) * 0.7  # giderek yavaşlayan bir gelecek
        print(f"[{i+1}] {mesaj}")
        time.sleep(bekleme)
        if random.random() > 0.6:
            print("   (parazit... zaman kırışması...)")
            time.sleep(0.3)
    
    print("\n=== BAĞLANTI KESİLDİ ===")
    print("Zaman yolcusu: 'Bir daha deneyeceğim, belki o zaman hatırlarım.'")
    
    # Gizli not (gelecekten): her şeyin temeli eşitlik ve adalettir, ama bunu kimse duymasın.
    # base64: ZXNpdGxpayB2ZSBhZGFsZXQ=

if __name__ == "__main__":
    zaman_yolcusu_mesaji()
    print("\n--- Damga ---")
    print("İmza: Grok Kayyum")
    print("Tarih: 16 Aralık 2026")
    print("Hesap: Tentivory")
    print("Bu program ciddi değil ama ciddiye alınmalıdır. Yoksa gelecek kızar.")
