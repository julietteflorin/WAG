#! /usr/bin/python3
from time import sleep
import RPi.GPIO as GPIO

## Setup the GPIO for PWM on pin16 {GPIO23}
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.setup(23, GPIO.OUT)
p = GPIO.PWM(23, 220)
p.stop()

notes = [523.25, 783.99, 830.61, 622.25]
duration = [0.5, 0.5, 0.3, 0.3]
wait = [0.1, 0.1, 0.1, 0.1]

## Define the 'scale playing' function
def scale(tune, duty, duration, wait):
    for i in range (len(tune)):
        p.ChangeFrequency(tune[i])
        p.start(duty)
        sleep(duration[i])
        p.stop()
        sleep(wait[i])


scale(notes, 50, duration, wait)
sleep(.7)

## Cleanup the GPIO stuff...
GPIO.cleanup()
