from motors.mbot_control import *
import time


print("Movement sensor test")


move_forward()


while True:

    distance = get_distance()

    print("Distance:", distance)

    if distance is not None and distance < 20:

        print("Obstacle detected")

        stop()

        break

    time.sleep(0.1)