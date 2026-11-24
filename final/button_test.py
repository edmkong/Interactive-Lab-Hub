"""Dr. Simi: Qwiic button reminder test.

Flashes the green LED on the Qwiic Button (the "dose is due" reminder).
When the button is pressed, the LED turns off.

Usage (on the Pi, with the venv active):
    python3 button_test.py            # flash once until pressed, then exit
    python3 button_test.py --repeat   # re-arm 3 s after each press (Ctrl+C to quit)
"""

import argparse
import time

import qwiic_button

BRIGHTNESS = 255      # 0-255
FLASH_PERIOD = 0.5    # seconds on, then seconds off
POLL = 0.02           # how often to check the button (seconds)
REARM_DELAY = 3       # seconds before flashing again with --repeat


def flash_until_pressed(button):
    """Blink the LED until the button is pressed, then turn it off."""
    led_on = False
    last_toggle = 0.0
    while not button.is_button_pressed():
        now = time.monotonic()
        if now - last_toggle >= FLASH_PERIOD:
            led_on = not led_on
            if led_on:
                button.LED_on(BRIGHTNESS)
            else:
                button.LED_off()
            last_toggle = now
        time.sleep(POLL)

    button.LED_off()
    print("Button pressed: light off.")

    # Wait for release so one press counts only once.
    while button.is_button_pressed():
        time.sleep(POLL)


def main():
    parser = argparse.ArgumentParser(description="Flash the Qwiic Button LED until pressed.")
    parser.add_argument("--repeat", action="store_true", help="flash again after each press")
    args = parser.parse_args()

    button = qwiic_button.QwiicButton()
    if not button.begin():
        raise SystemExit("Qwiic Button not found. Check the Qwiic cable (i2cdetect should show 6f).")

    button.LED_off()
    try:
        while True:
            print("Flashing... press the button.")
            flash_until_pressed(button)
            if not args.repeat:
                break
            time.sleep(REARM_DELAY)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        button.LED_off()


if __name__ == "__main__":
    main()
