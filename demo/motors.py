import RPi.GPIO as GPIO
import time

# =========================
# GPIO Setup
# =========================
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# =========================
# SERVO SETUP
# =========================
SERVO_PIN = 18
GPIO.setup(SERVO_PIN, GPIO.OUT)

servo = GPIO.PWM(SERVO_PIN, 50)
servo.start(0)

HOME_ANGLE = 120
DROP_ANGLE = 170


def set_angle(angle):
    duty = 2 + (angle / 18)
    servo.ChangeDutyCycle(duty)
    time.sleep(0.6)
    servo.ChangeDutyCycle(0)


def initialize_servo():
    print("→ Moving servo to HOME")
    set_angle(HOME_ANGLE)


def open_flap():
    print("→ Opening flap")
    set_angle(DROP_ANGLE)
    time.sleep(1)


def close_flap():
    print("→ Returning HOME")
    set_angle(HOME_ANGLE)


# =========================
# STEPPER SETUP
# =========================
STEPPER_PINS = [17, 23, 24, 25]

for pin in STEPPER_PINS:
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, 0)

STEP_SEQUENCE = [
    [1,0,0,0],
    [1,1,0,0],
    [0,1,0,0],
    [0,1,1,0],
    [0,0,1,0],
    [0,0,1,1],
    [0,0,0,1],
    [1,0,0,1]
]

STEP_DELAY = 0.001


def step_motor(steps, direction=1):
    sequence = STEP_SEQUENCE if direction == 1 else STEP_SEQUENCE[::-1]

    for _ in range(steps):
        for step in sequence:
            for pin in range(4):
                GPIO.output(STEPPER_PINS[pin], step[pin])
            time.sleep(STEP_DELAY)


def rotate_right(steps=200):
    print("→ Rotating RIGHT")
    step_motor(steps, direction=1)


def rotate_left(steps=200):
    print("→ Rotating LEFT")
    step_motor(steps, direction=-1)


def cleanup():
    servo.stop()
    GPIO.cleanup()


#--------------------------------
def execute_action(category):
    print(f"\n=== EXECUTING ACTION FOR: {category} ===")

    steps = 200  # adjust based on your setup

    if category == "plastic":
        rotate_right(steps)
        open_flap()
        close_flap()
        rotate_left(steps)  # return home

    elif category == "paper":
        rotate_left(steps)
        open_flap()
        close_flap()
        rotate_right(steps)  # return home

    elif category == "general":
        open_flap()
        close_flap()

    print("→ Action complete\n")