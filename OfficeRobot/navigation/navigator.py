print("NAVIGATOR LOADED")


from motors.mbot_control import (
    get_distance,
    move_forward,
    move_backward,
    turn_left,
    turn_right,
    stop
)

import time



def execute_action(action):

    print("NAVIGATOR RECEIVED:", action)


    distance = get_distance()


    print("CURRENT DISTANCE:", distance)



    if distance is not None and distance < 20:

        print("OBSTACLE DETECTED - OVERRIDE")

        stop()

        time.sleep(0.3)

        turn_left()

        return



    if action == "MOVE_FORWARD":

        move_forward()


    elif action == "MOVE_BACKWARD":

        move_backward()


    elif action == "TURN_LEFT":

        turn_left()


    elif action == "TURN_RIGHT":

        turn_right()


    elif action == "STOP":

        stop()