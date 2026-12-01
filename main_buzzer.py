import time
from machine import I2C, Pin
import drv2605

# 1. Configuration du bus I2C pour ESP32-S3
# Modifiez scl et sda selon vos broches réelles
I2C_SCL_PIN = 9
I2C_SDA_PIN = 8

i2c = I2C(0, scl=Pin(I2C_SCL_PIN), sda=Pin(I2C_SDA_PIN), freq=400000)

# 2. Vérification de la présence du composant sur le bus I2C (0x5A = 90 en décimal)
devices = i2c.scan()
print("Appareils I2C détectés :", [hex(device) for device in devices])

if 0x5A not in devices:
    raise RuntimeError(
        "DRV2605L non détecté à l'adresse 0x5A ! Vérifiez le câblage SDA/SCL et l'alimentation."
    )

# 3. Initialisation du DRV2605L
drv = drv2605.DRV2605(i2c, address=0x5A)

# Sélection du mode de moteur (ROM de bibliothèque d'effets)
# 1-5 = Moteur ERM (Masse rotative excentrique)
# 6 = Moteur LRA (Actuateur résonant linéaire)
# Ajustez selon votre type de vibreur (souvent ERM par défaut, bibliothèque 1)
drv.library = 1

print("--- Début du test des effets haptiques ---")

# 4. Boucle de test des effets (La bibliothèque contient 123 effets)
# Test de quelques effets significatifs :
# 1 : Clic fort (100%)
# 14 : Impulsion douce
# 47 : Effet d'alerte / Alarme
# 58 : Double clic fort
# 118 : Effet de transition / Rampe
effets_a_tester = [1, 12, 14, 47, 58, 88, 118]

try:
    # Test des effets ciblés
    for effet_id in effets_a_tester:
        print(f"Lecture de l'effet N°{effet_id}")
        drv.sequence[0] = drv2605.Effect(effet_id)
        drv.play()
        time.sleep(1.5)  # Pause pour bien ressentir la vibration

    print("\n--- Parcours automatique des 15 premiers effets ---")
    for i in range(1, 16):
        print(f"Effet {i}")
        drv.sequence[0] = drv2605.Effect(i)
        drv.play()
        time.sleep(1.0)

except KeyboardInterrupt:
    print("\nTest interrompu par l'utilisateur.")

finally:
    # Arrêt propre du moteur
    drv.stop()
    print("Test terminé, moteur arrêté.")