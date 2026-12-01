# This code has been used to find tested pins and has been written by Gemini

from machine import Pin, I2C

paires = [
    (5, 6), (6, 5),   # D4 / D5 (broches I2C standards XIAO ESP32S3)
    (4, 5), (5, 4),   # D3 / D4
    (1, 2), (2, 1),   # D0 / D1
    (2, 3), (3, 2),   # D1 / D2
    (3, 4), (4, 3),   # D2 / D3
    (7, 8), (8, 7),   # D8 / D9
    (8, 9), (9, 8)    # D9 / D10
]

trouve = False

for sda, scl in paires:
    res = I2C(0, scl=Pin(scl), sda=Pin(sda), freq=100000).scan()
    if res:
        print(f"TROUVÉ -> SDA={sda}, SCL={scl} | Adresse={[hex(a) for a in res]}")
        trouve = True

if not trouve:
    print("ÉCHEC -> Aucun capteur détecté sur les broches testées.")