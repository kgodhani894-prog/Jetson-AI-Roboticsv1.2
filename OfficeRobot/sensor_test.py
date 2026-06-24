print("Sensor test started")

from motors.mbot_control import get_distance

print("Imported motor file")

import time

while True:
    print("Loop running")

    distance = get_distance()

    print("Distance:", distance)

    time.sleep(1)