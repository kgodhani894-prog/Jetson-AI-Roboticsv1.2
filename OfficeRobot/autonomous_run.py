from navigation.autonomous import explore
from motors.mbot_control import stop
import time


try:

    explore()


except KeyboardInterrupt:

    print("\nEmergency stop activated")

    stop()

    time.sleep(0.5)

    print("Robot stopped safely")