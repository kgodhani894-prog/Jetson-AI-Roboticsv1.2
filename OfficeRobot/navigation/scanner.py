from motors.mbot_control import (
    get_distance,
    turn_left,
    turn_right,
    stop
)

import time



TURN_TIME = 1.5



def scan_direction(direction):

    stop()

    time.sleep(0.2)



    if direction == "LEFT":

        turn_left()

        time.sleep(TURN_TIME)

        stop()



    elif direction == "RIGHT":

        turn_right()

        time.sleep(TURN_TIME)

        stop()



    time.sleep(0.5)



    distance = get_distance()



    print(
        direction,
        "distance:",
        distance
    )


    return distance




def scan_area():


    print("Starting scan")



    # Look left

    left_distance = scan_direction(
        "LEFT"
    )



    # Return to center

    turn_right()

    time.sleep(TURN_TIME)

    stop()

    time.sleep(0.3)



    # Look right

    turn_right()

    time.sleep(TURN_TIME)

    stop()

    time.sleep(0.5)



    right_distance = get_distance()



    print(
        "RIGHT distance:",
        right_distance
    )



    # Return center

    turn_left()

    time.sleep(TURN_TIME)

    stop()



    print(
        "SCAN COMPLETE"
    )



    if left_distance is None:
        left_distance = 0


    if right_distance is None:
        right_distance = 0



    if left_distance > right_distance:

        print(
            "BEST PATH: LEFT"
        )

        return "LEFT"



    else:

        print(
            "BEST PATH: RIGHT"
        )

        return "RIGHT"