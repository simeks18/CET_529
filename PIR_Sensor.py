## PIR.py

import lgpio
import time

# Open gpiochip4
CHIP_NUM = 4
h = lgpio.gpiochip_open(CHIP_NUM)

# Define GPIO line numbers (chip-relative lines as in your gpiod code)
RED_PIN   = 18
GREEN_PIN = 27
BLUE_PIN  = 22
PIR_PIN   = 17

# Claim GPIOs: outputs for RGB LED, input for PIR
lgpio.gpio_claim_output(h, 0, RED_PIN,   0)   # start off
lgpio.gpio_claim_output(h, 0, GREEN_PIN, 0)
lgpio.gpio_claim_output(h, 0, BLUE_PIN,  0)
# For inputs, just pass (handle, gpio); flags default to no pulls
lgpio.gpio_claim_input(h, PIR_PIN)

def set_led_color(r, g, b):
    lgpio.gpio_write(h, RED_PIN,   1 if r else 0)
    # [=== What does the above code line do? ===]
    # Sets the LED color to red if r is 1, otherwise turns it off.

    lgpio.gpio_write(h, GREEN_PIN, 1 if g else 0)
    # [=== What does the above code line do? ===]
    # Sets the LED color to green if g is 1, otherwise turns it off.

    lgpio.gpio_write(h, BLUE_PIN,  1 if b else 0)
    # [=== What does the above code line do? ===]


try:
    while True:
        pir_val = lgpio.gpio_read(h, PIR_PIN)
        # [=== What does the above code line do? ===]
        # Reads the value of the PIR sensor (1 if motion is detected, 0 otherwise)

        if pir_val == 1:  # Motion detected
            set_led_color(1, 1, 0)  # Yellow (Red + Green)
        else:
            set_led_color(0, 0, 1)  # Blue
        time.sleep(0.1)

except KeyboardInterrupt:
    pass

finally:
    # Set outputs low before release (optional but polite)
    set_led_color(0, 0, 0)
    # Release individual lines
    lgpio.gpio_free(h, RED_PIN)
    lgpio.gpio_free(h, GREEN_PIN)
    lgpio.gpio_free(h, BLUE_PIN)
    lgpio.gpio_free(h, PIR_PIN)
    # Close chip handle
    lgpio.gpiochip_close(h)
