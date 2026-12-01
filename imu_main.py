#--------------- IMU DATA RECEPTION CODE --------------------
# --- Written with IA Agent(Gemini) and group member --------
# - Last update : 01/12/26 by Adélie 

import serial
import csv
import time
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque

#--------------- COMMUNICATION SERIAL PORTS --------------------

PORT = 'COM10' #Port sélectionné
BAUD = 115200  #Baudrate
MAX_POINTS = 100

#--------------- DATA FILE CREATION --------------------

participant = "Adélie";
mouvement = "haussement";
num_seq = 2;

nom_fichier_csv = f"data_{participant}_{mouvement}_{num_seq}_{datetime.now()}.csv"


yaw_data = deque([0.0] * MAX_POINTS, maxlen=MAX_POINTS)
pitch_data = deque([0.0] * MAX_POINTS, maxlen=MAX_POINTS)
roll_data = deque([0.0] * MAX_POINTS, maxlen=MAX_POINTS)

ser = serial.Serial(PORT, BAUD, timeout=0.1)
ser.dtr = True
ser.rts = False

csv_file = open(nom_fichier_csv, mode='w', newline='', encoding='utf-8')
csv_writer = csv.writer(csv_file, delimiter=';')

csv_writer.writerow([
    'Timestamp',
    'Yaw_deg', 'Pitch_deg', 'Roll_deg',
    'AccLin_X_ms2', 'AccLin_Y_ms2', 'AccLin_Z_ms2',
    'AccBrut_X_ms2', 'AccBrut_Y_ms2', 'AccBrut_Z_ms2',
    'MagBrut_X_uT', 'MagBrut_Y_uT', 'MagBrut_Z_uT',
    'GyroBrut_X_dps', 'GyroBrut_Y_dps', 'GyroBrut_Z_dps'
])

t_depart = time.time()

fig, ax = plt.subplots(figsize=(10, 5))
line_yaw, = ax.plot(yaw_data, label='Yaw (Cap)', color='tab:blue')
line_pitch, = ax.plot(pitch_data, label='Pitch', color='tab:orange')
line_roll, = ax.plot(roll_data, label='Roll', color='tab:green')

#--------------- SERIAL PLOTTER (monitor live IMU mouvements)--------------------
ax.set_ylim(-185, 365)
ax.set_title("Orientation BNO055 en temps réel")
ax.set_ylabel("Angle (°)")
ax.set_xlabel("Échantillons")
ax.legend(loc='upper right')
ax.grid(True)

def update(frame):
    while ser.in_waiting:
        try:
            line = ser.readline().decode('utf-8', errors='ignore').strip()
            if line.startswith("DATA:"):
                vals = [float(x) for x in line[5:].split(',')]
                if len(vals) == 15:
                    # Mise à jour du graphique avec les 3 angles
                    yaw_data.append(vals[0])
                    pitch_data.append(vals[1])
                    roll_data.append(vals[2])
                    
                    # Écriture de toutes les données dans le CSV
                    maintenant = datetime.now().strftime('%H:%M:%S.%f')[:-3]
                    temps_ecoule = round(time.time() - t_depart, 3)
                    csv_writer.writerow([maintenant, temps_ecoule] + vals)
        except Exception:
            pass

    line_yaw.set_ydata(yaw_data)
    line_pitch.set_ydata(pitch_data)
    line_roll.set_ydata(roll_data)
    return line_yaw, line_pitch, line_roll

ani = FuncAnimation(fig, update, interval=50, blit=True, cache_frame_data=False)

try:
    plt.show()
finally:
    ser.close()
    csv_file.flush()
    csv_file.close()
    print(f"Enregistrement terminé. Fichier généré : {nom_fichier_csv}")