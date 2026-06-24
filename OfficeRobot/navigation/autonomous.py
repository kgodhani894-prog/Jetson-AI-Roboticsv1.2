from motors.mbot_control import *
import time


OBSTACLE_DISTANCE = 40

TURN_TIME = 1.5   # 90 degree turn



def get_safe_distance():

    distance = get_distance()

    if distance is None:

        return 400

    return distance





def scan_environment():


    print("Starting environment scan")


    readings = []


    directions = [
        "FRONT",
        "RIGHT",
        "BACK",
        "LEFT"
    ]



    for direction in directions:


        stop()

        time.sleep(0.2)



        distance = get_safe_distance()



        print(
            direction,
            ":",
            distance,
            "cm"
        )



        readings.append(
            distance
        )



        turn_right()

        time.sleep(
            TURN_TIME
        )



    stop()


    return readings





def turn_to_best_direction(readings):


    best_index = readings.index(
        max(readings)
    )


    print(
        "Best direction:",
        best_index
    )



    # Scan ends facing original direction

    # Turn to selected direction


    if best_index == 0:

        # front

        return



    elif best_index == 1:

        # right

        turn_right()

        time.sleep(
            TURN_TIME
        )



    elif best_index == 2:

        # back

        turn_right()

        time.sleep(
            TURN_TIME * 2
        )



    elif best_index == 3:

        # left

        turn_left()

        time.sleep(
            TURN_TIME
        )



    stop()

    time.sleep(0.2)







def explore():


    print(
        "Autonomous navigation started"
    )



    while True:


        distance = get_safe_distance()



        print(
            "Front distance:",
            distance
        )



        if distance > OBSTACLE_DISTANCE:


            move_forward()



        else:


            print(
                "Obstacle detected"
            )


            stop()

            time.sleep(0.3)



            readings = scan_environment()



            turn_to_best_direction(
                readings
            )



            move_forward()



        time.sleep(0.1)