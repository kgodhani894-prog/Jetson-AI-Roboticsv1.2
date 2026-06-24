import ollama
import sys
import os


# Add OfficeRobot folder to Python path
sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)


from navigation.navigator import execute_action



def ask_ai(message):

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": """
You are the AI control system for an office robot.

Convert user commands into ONLY ONE action:

MOVE_FORWARD
MOVE_BACKWARD
TURN_LEFT
TURN_RIGHT
STOP

Examples:

move forward -> MOVE_FORWARD
go ahead -> MOVE_FORWARD
back up -> MOVE_BACKWARD
turn left -> TURN_LEFT
turn right -> TURN_RIGHT
stop -> STOP

Return only the action.
No explanations.
"""
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response["message"]["content"].strip()



if __name__ == "__main__":

    while True:

        command = input("Command: ")

        if command.lower() == "exit":
            break


        answer = ask_ai(command)

        print("AI:", answer)


        execute_action(answer)