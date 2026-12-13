"""Dr. Simi: servo test.

Moves a servo on the SparkFun Pi Servo pHAT from 0 to 120 degrees,
holds it there, then returns it to 0.

Setup (on the Pi, once):
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Usage (on the Pi, with the venv active):
    python3 servo_test.py                 # channel 0, 0 -> 120 -> 0
    python3 servo_test.py --channel 1     # a different compartment's servo
    python3 servo_test.py --angle 90      # a different open angle
    python3 servo_test.py --stay          # move to the angle and leave it there
"""

import argparse
import time

import pi_servo_hat

HOME_ANGLE = 0      # closed position
OPEN_ANGLE = 120    # dispense position
SWING = 90          # library default: 1 unit ~= 1 real degree on a 9g servo
                    # (0-90 maps to 1-2 ms pulses; Lab 4 used this with 0-120)
STEP_DELAY = 0.01   # seconds per degree; smaller = faster
HOLD_SECONDS = 1.5  # how long to stay open before closing


def move(servo, channel, start, end):
    """Move one degree at a time so the motion is smooth, not a jolt."""
    step = 1 if end >= start else -1
    for angle in range(start, end + step, step):
        servo.move_servo_position(channel, angle, SWING)
        time.sleep(STEP_DELAY)


def main():
    parser = argparse.ArgumentParser(description="Move a Pi Servo pHAT servo.")
    parser.add_argument("--channel", type=int, default=0, help="servo channel (0-15)")
    parser.add_argument("--angle", type=int, default=OPEN_ANGLE, help="target angle")
    parser.add_argument("--stay", action="store_true", help="don't return to home")
    args = parser.parse_args()

    servo = pi_servo_hat.PiServoHat()
    servo.restart()

    try:
        print(f"Channel {args.channel}: homing to {HOME_ANGLE} degrees")
        servo.move_servo_position(args.channel, HOME_ANGLE, SWING)
        time.sleep(0.5)

        print(f"Channel {args.channel}: moving to {args.angle} degrees")
        move(servo, args.channel, HOME_ANGLE, args.angle)

        if not args.stay:
            time.sleep(HOLD_SECONDS)
            print(f"Channel {args.channel}: returning to {HOME_ANGLE} degrees")
            move(servo, args.channel, args.angle, HOME_ANGLE)
    except KeyboardInterrupt:
        print("\nStopped. Returning home.")
        servo.move_servo_position(args.channel, HOME_ANGLE, SWING)

    print("Done.")


if __name__ == "__main__":
    main()
