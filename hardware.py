# hardware.py
from machine import Pin, I2C, ADC
import bme280
import time
import micropython

micropython.alloc_emergency_exception_buf(100)

class SistemaIndoor:
    def __init__(self, pin_valvula, pin_trigger, pin_echo, pin_adc, bus_i2c, direccion_bme=0x76):
        self.inicio_us = 0
        self.duracion_us = 0
        self.flag_medicion_lista = False

        self.sensor_ambiente = bme280.BME280(i2c=bus_i2c, address=direccion_bme)

        self.adc_suelo = ADC(Pin(pin_adc))
        self.adc_suelo.atten(ADC.ATTN_11DB)
        self.adc_suelo.width(ADC.WIDTH_12BIT)

        self.valvula = Pin(pin_valvula, Pin.OUT)
        self.valvula.value(0) 

        self.trigger = Pin(pin_trigger, Pin.OUT)
        self.pin_echo = Pin(pin_echo, Pin.IN)
        
        self.pin_echo.irq(
            trigger = Pin.IRQ_RISING | Pin.IRQ_FALLING,
            handler = self.manejador_eco,
            hard = True
        )

    def manejador_eco(self, pin):
        if pin.value() == 1:
            self.inicio_us = time.ticks_us()
        else:
            self.duracion_us = time.ticks_diff(time.ticks_us(), self.inicio_us)
            self.flag_medicion_lista = True

    def disparar_ultrasonico(self):
        self.trigger.value(0)
        time.sleep_us(2)
        self.trigger.value(1)
        time.sleep_us(10)
        self.trigger.value(0)
        
    def controlar_valvula(self, estado):
        self.valvula.value(estado)
