import network
import time

def conectar_wifi():
    #CREANDO LA INTERFAZ DEL ESP32 COMO CLIENTE
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    #EMPEZAR LA CONEXION
    wlan.connect('alumnosInfo','InformaticaUNLP')
    intentos = 0
    while not wlan.isconnected() and intentos <10:
        print('Intentando')
        time.sleep(1)
        intentos+=1


    if wlan.isconnected():
        #MOSTRAR IP OBTENIDA
        print(f"CONECTADO! Configuracion de red {wlan.ifconfig()}")
    else:
        print("No se pudo conectar :P")
