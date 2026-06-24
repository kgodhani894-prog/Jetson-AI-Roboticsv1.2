from motors.mbot_control import turn_left
from motors.mbot_control import stop

import time


print("Starting turn")

turn_left()

time.sleep(1.5)

stop()

print("Finished")