from time import sleep
import RPi.GPIO as GPIO
from pijuice import PiJuice # Import pijuice module

pijuice = PiJuice(1, 0x14) # Instantiate PiJuice interface object

## Setup the GPIO for PWM on pin16 {GPIO26}
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.setup(23, GPIO.OUT)
p = GPIO.PWM(23, 220)
p.stop()

notes = [32.70, 65.41, 130.81, 261.63, 523.25, 1046.50, 2093, 4186.01, 8372.02, 16744.04]

battery = floor(pijuice.status.GetChargeLevel()/10)

p.ChangeFrequency(notes[i])
p.start(50)
sleep(1)
p.stop()
sleep(0.5)

## Cleanup the GPIO stuff...
GPIO.cleanup()
