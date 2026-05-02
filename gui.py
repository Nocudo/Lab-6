import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle
import sys

puerto_serial = 'COM6' 
baud_rate = 115200

try:
    ser = serial.Serial(puerto_serial, baud_rate, timeout=0.1)
except Exception as e:
    print(f"Error al abrir el puerto: {e}")
    sys.exit()

fig, (ax1, ax2) = plt.subplots(1, 2, gridspec_kw={'width_ratios': [3, 1]}, figsize=(10, 5))

tiempos = []
temperaturas = []
contador = 0

ax2.axis('off')
ax2.set_xlim(0, 1)
ax2.set_ylim(0, 2)

circulo_bombilla = Circle((0.5, 1.5), 0.3, color='gray')
ax2.add_patch(circulo_bombilla)
ax2.text(0.5, 1.9, 'Bombilla', horizontalalignment='center', fontsize=12, fontweight='bold')

circulo_ventilador = Circle((0.5, 0.5), 0.3, color='gray')
ax2.add_patch(circulo_ventilador)
ax2.text(0.5, 0.9, 'Ventilador', horizontalalignment='center', fontsize=12, fontweight='bold')

def actualizar(frame):
    global contador
    if ser.in_waiting > 0:
        try:
            linea = ser.readline().decode('utf-8', errors='ignore').strip()
            if linea.startswith('(') and linea.endswith(')'):
                datos = linea[1:-1].split(',')
                if len(datos) == 3:
                    temp = float(datos[0].strip())
                    estado_bombilla = int(datos[1].strip())
                    estado_ventilador = int(datos[2].strip())

                    tiempos.append(contador)
                    temperaturas.append(temp)
                    contador += 1

                    if len(tiempos) > 50:
                        tiempos.pop(0)
                        temperaturas.pop(0)

                    ax1.clear()
                    ax1.plot(tiempos, temperaturas, color='blue', marker='o', linestyle='-')
                    
                    ax1.axhline(y=30, color='orange', linestyle='--', linewidth=1.5, label='Umbral Bombilla (30°C)')
                    ax1.axhline(y=60, color='red', linestyle='--', linewidth=1.5, label='Umbral Ventilador (60°C)')
                    
                    ax1.set_title(f'Temperatura Actual: {temp:.2f} °C')
                    ax1.set_xlabel('Lecturas')
                    ax1.set_ylabel('Temperatura (°C)')
                    ax1.legend(loc='upper left')
                    ax1.grid(True)
                    
                    if temperaturas:
                        min_y = min(min(temperaturas)-5, 25)
                        max_y = max(max(temperaturas)+5, 65)
                        ax1.set_ylim(min_y, max_y)
                    
                    if estado_bombilla == 1:
                        circulo_bombilla.set_color('yellow')
                    else:
                        circulo_bombilla.set_color('gray')

                    if estado_ventilador == 1:
                        circulo_ventilador.set_color('green')
                    else:
                        circulo_ventilador.set_color('gray')

        except Exception:
            pass

ani = animation.FuncAnimation(fig, actualizar, interval=100, cache_frame_data=False)

try:
    plt.tight_layout()
    fig.canvas.manager.full_screen_toggle()
    plt.show()
except KeyboardInterrupt:
    pass
finally:
    if ser.is_open:
        ser.close()