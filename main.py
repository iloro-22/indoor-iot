from hardware import SistemaIndoor
from umqtt.simple import MQTTClient
from machine import Pin,I2C

bus_i2c = I2C(0, sda=Pin(21), scl=Pin(22), freq=400000)

carpa_principal=SistemaIndoor(
    pin_valvula=25,
    pin_trigger=13,
    pin_echo=12,
    pin_adc=32,
    bus_i2c=bus_i2c,
    direccion_bme=0x76
)

# Variables para manejar los tiempos sin usar time.sleep()
ultimo_disparo_ultrasonico = time.ticks_ms()
ultimo_print_sensores = time.ticks_ms()

MQTT_BROKER = "192.168.1.54"
CLIENT_ID = "ESP_LOBO"

def enviar_dato(valor,topic):
    try:
        client = MQTTClient(CLIENT_ID,MQTT_BROKER)
        client.connect()
        payload = str(valor).encode('utf-8')
        client.publish(topic,payload)
        print(f"Dato enviado a mosquitto : {payload} C")
        client.disconnect()
    except OSError as e:
        print("Error en mqtt --> ",e)


while True:

    #leer variables ambientales
    hum_aire,presion,temperatura = carpa_principal.sensor_ambiente.values
    hum_suelo = carpa_principal.adc_suelo.read()

    #disparar el sensor nivel de agua cada 2s
    if time.ticks_diff(time.tick_ms(),ultimo_disparo_ultrasonico)>2000:
        carpa_principal.disparar_ultrasonico()
        ultimo_disparo_ultrasonico=time.ticks_ms()
    #tratamiento interrupcion
    if carpa_principal.flag_medicion_lista:
        distancia_agua=(carpa_principal.duracion_us * 0.0343)/2
        carpa_principal.flag_medicion_lista = False #bajar flag
