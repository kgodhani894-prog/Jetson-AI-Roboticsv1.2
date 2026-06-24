import serial
import time
import threading


mbot = None

latest_distance = None

current_command = "S"

running = True

command_lock = threading.Lock()



try:

    mbot = serial.Serial(
        "COM7",
        115200,
        timeout=1
    )

    time.sleep(3)

    print("Connected to mBot")


except Exception as e:

    print("Could not connect to mBot:")
    print(e)





def read_serial():

    global latest_distance


    while running and mbot:

        try:

            line = mbot.readline().decode(
                errors="ignore"
            ).strip()


            if line.startswith("DISTANCE:"):

                try:

                    latest_distance = int(
                        line.replace("DISTANCE:", "")
                    )

                except:

                    pass


        except:

            pass





if mbot:

    threading.Thread(
        target=read_serial,
        daemon=True
    ).start()





def heartbeat():

    while running:

        with command_lock:

            command = current_command


        if mbot:

            mbot.write(command.encode())


        time.sleep(0.2)





if mbot:

    threading.Thread(
        target=heartbeat,
        daemon=True
    ).start()





def get_distance():

    return latest_distance





def send_command(command):

    global current_command


    with command_lock:

        current_command = command





def move_forward():

    send_command("F")



def move_backward():

    send_command("B")



def turn_left():

    send_command("L")



def turn_right():

    send_command("R")



def stop():

    global current_command


    with command_lock:

        current_command = "S"


    if mbot:

        # Remove any old movement commands
        mbot.reset_output_buffer()

        mbot.write(b"S")

        time.sleep(0.05)

        mbot.write(b"S")