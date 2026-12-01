# This code has been used to send basic data and has been written by Gemini

from machine import Pin, I2C
import time
import struct

time.sleep_ms(700)

i2c = I2C(0, scl=Pin(6), sda=Pin(5), freq=100000)
BNO055_ADDR = 0x28

REG_OPR_MODE = 0x3D
REG_PWR_MODE = 0x3E
REG_SYS_TRIGGER = 0x3F

# Initialisation complète en mode NDOF
i2c.writeto_mem(BNO055_ADDR, REG_OPR_MODE, bytes([0x00]))
time.sleep_ms(30)
i2c.writeto_mem(BNO055_ADDR, REG_SYS_TRIGGER, bytes([0x20]))
time.sleep_ms(700)
i2c.writeto_mem(BNO055_ADDR, REG_PWR_MODE, bytes([0x00]))
time.sleep_ms(10)
i2c.writeto_mem(BNO055_ADDR, REG_SYS_TRIGGER, bytes([0x00]))
time.sleep_ms(10)
i2c.writeto_mem(BNO055_ADDR, REG_OPR_MODE, bytes([0x0C]))
time.sleep_ms(50)

while True:
    try:
        # Lecture des 9 axes bruts + angles d'Euler (0x08 à 0x1F = 24 octets)
        raw_and_euler = i2c.readfrom_mem(BNO055_ADDR, 0x08, 24)
        ax, ay, az, mx, my, mz, gx, gy, gz, yaw, roll, pitch = struct.unpack('<12h', raw_and_euler)
        
        # Lecture des accélérations linéaires sans gravité (0x28 à 0x2D = 6 octets)
        lin_acc = i2c.readfrom_mem(BNO055_ADDR, 0x28, 6)
        lax, lay, laz = struct.unpack('<3h', lin_acc)
        
        # Formatage d'une ligne CSV compacte de 15 valeurs
        valeurs = [
            f"{yaw/16.0:.2f}", f"{pitch/16.0:.2f}", f"{roll/16.0:.2f}",
            f"{lax/100.0:.3f}", f"{lay/100.0:.3f}", f"{laz/100.0:.3f}",
            f"{ax/100.0:.3f}", f"{ay/100.0:.3f}", f"{az/100.0:.3f}",
            f"{mx/16.0:.2f}", f"{my/16.0:.2f}", f"{mz/16.0:.2f}",
            f"{gx/16.0:.2f}", f"{gy/16.0:.2f}", f"{gz/16.0:.2f}"
        ]
        print("DATA:" + ",".join(valeurs))
        
    except Exception as e:
        print(f"Erreur:{e}")
        
    time.sleep_ms(50)  # 20 Hz