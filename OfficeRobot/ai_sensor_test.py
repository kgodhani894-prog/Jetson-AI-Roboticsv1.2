import ollama
from motors.mbot_control import get_distance
import time


while True:

    distance = get_distance()

    if distance is None:
        continue


    prompt = f"""
You control a robot.

The robot sees an obstacle at {distance} centimeters.

Follow these exact rules:

0-19 cm:
TURN_LEFT

20-400 cm:
MOVE_FORWARD

Your response must be exactly one of these:
MOVE_FORWARD
TURN_LEFT

No explanation.
Only the action.
"""


    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": "You are a robot controller. Follow instructions exactly."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )


    decision = response["message"]["content"].strip()


    print(
        "Distance:",
        distance,
        "cm | AI Decision:",
        decision
    )


    time.sleep(1)