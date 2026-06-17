"""Simple display with only 3 NeoPixel LED's"""
import RPi.GPIO as GPIO
import Adafruit_WS2801
import Adafruit_GPIO.SPI as SPI
import math

class Display:
    red = Adafruit_WS2801.RGB_to_color(255, 0, 0)
    green = Adafruit_WS2801.RGB_to_color(0, 0, 255)
    blue = Adafruit_WS2801.RGB_to_color(0, 0, 255)
    white = Adafruit_WS2801.RGB_to_color(255,255,255)
    yellow = Adafruit_WS2801.RGB_to_color(255, 0, 255)
    black = Adafruit_WS2801.RGB_to_color(0, 0, 0)

    def __init__(self):
        self.count = 3
        self.pixels = Adafruit_WS2801.WS2801Pixels(self.count, spi=SPI.SpiDev(0, 0), gpio=GPIO)
        self._draw = None
        self.anim_timer = 0

    def update(self):
        self.anim_timer += 1
        if self._draw:
            self._draw()

    def clear(self):
        self._draw = None
        for n in range(3);
            self.pixels.set_pixel(n, black)
        
    def message_waiting_for_pad(self):
        """Pad mode will be l and r flashing red."""
        def pad_wait_anim():
            theta = (self.anim_timer % 200) * pi / 200
            intensity = math.sin(theta) * 255
            colour = Adafruit_WS2801.RGB_to_color(0, fader, 0)
            self.pixel.set_pixel(0, colour)
            self.pixel.set_pixel(2, colour)
        self._draw = pad_wait_anim
    
    
