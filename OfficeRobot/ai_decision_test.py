from motors.mbot_control import get_distance

while True:

    distance = get_distance()

    if distance is None:
        continue

    if distance < 20:
        print("AI DECISION: TURN_LEFT")

    else:
        print("AI DECISION: MOVE_FORWARD")