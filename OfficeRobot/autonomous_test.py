from motors.mbot_control import (
    get_distance,
    move_forward,
    turn_left,
    stop
)

import time

print("Autonomous mode started")

while True:

    distance = get_distance()

    if distance is None:
        continue

    print("Distance:", distance)

    if distance < 20:

        print("Obstacle detected -> Turning")

        stop()
        time.sleep(0.5)

        turn_left()
        time.sleep(0.8)

        stop()
        time.sleep(0.5)

    else:

        move_forward()

    time.sleep(0.1)