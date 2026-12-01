# This code has been used to find sensors pins and has been written by Gemini

from machine import Pin, I2C

# Broches GPIO sûres et utilisables sur ESP32-S3 (hors USB 19/20 et Flash/PSRAM 26-37)
pins_s3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48]
trouve = False

print("Scan I2C complet ESP32-S3 en cours...")
for sda in pins_s3:
    for scl in pins_s3:
        if sda != scl:
            try:
                res = I2C(0, scl=Pin(scl), sda=Pin(sda), freq=100000).scan()
                if res and len(res) < 5:  # Filtre les faux positifs
                    print(f"SUCCÈS -> SDA=GPIO{sda}, SCL=GPIO{scl} | Adresse={[hex(x) for x in res]}")
                    trouve = True
            except Exception:
                pass

if not trouve:
    print("Aucun capteur trouvé sur les GPIO de l'ESP32-S3.")