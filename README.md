Sensores:
BME280 para medir presion atmosferica, temperatura y humedad del aire.3 I2C GPIO 22(clock) y 21 (datos)
Sensor Capacitivo de Humedad de Suelo v1.2. ADC GPIO32
Sensor Ultrasónico HC-SR04 GPIO34
Electro Valvula: No regar por tiempo ("abrir 10 segundos"), sino por volumen o estado del sensor. Debes integrar un temporizador de seguridad en tu código: si pasan más de X minutos y el sensor de humedad no cambió, cortar suministro por error.
Electroválvula: 12V DC, Normalmente Cerrada (NC), 1/2" o 1/4" (según tu manguera).Transistor MOSFET: IRLZ44N (N-Channel Logic Level).
Diodo de protección: 1N4007 (Diodo rectificador).Resistencias: 10k $\Omega$ (para el pull-down) y 100 $\Omega$ (para protección de Gate).
Distribución: Manguera de polietileno de 4mm o 6mm, filtro de malla en línea y goteros compensados (ajustables o de caudal fijo).

manejo de los tanque
La secuencia física es así:
El armado: Conectás la manguera que baja del tanque principal directamente a una válvula de flotante (una boyita de plástico con una palanca) instalada adentro del tupper secundario.

El reposo: El tupper secundario está lleno. El agua empuja la boya hacia arriba, la palanca hace presión contra el tapón interno y corta herméticamente el paso de agua del tanque principal.

El riego (Acá entra tu código): El ESP32 le manda el 1 al MOSFET, abriendo la electroválvula que está conectada a la salida del tupper secundario.

La recarga automática: Al salir agua hacia el indoor, el nivel del tupper secundario baja. La boya cae por gravedad, abriendo mecánicamente el paso y dejando entrar agua del tanque principal a la misma velocidad que sale por abajo.

El corte: Cuando el ESP32 manda el 0 y termina el riego, el tupper secundario se termina de llenar en un par de segundos, la boya sube y vuelve a sellar la entrada sola.


PARA INSTANCIAR LOS INDOOR

# En tu main.py:
carpa_vegetacion = SistemaIndoor(pin_valvula=25, pin_trigger=13, pin_echo=12)
carpa_floracion = SistemaIndoor(pin_valvula=26, pin_trigger=27, pin_echo=14)
