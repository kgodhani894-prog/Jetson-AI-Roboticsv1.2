from vision.camera import get_frame

import cv2


print("Improved vision obstacle detection started")


while True:


    frame = get_frame()


    if frame is None:

        print("No frame")

        break



    height, width, _ = frame.shape



    # Region directly ahead of robot

    region = frame[
        int(height * 0.45):int(height * 0.90),
        int(width * 0.25):int(width * 0.75)
    ]



    gray = cv2.cvtColor(
        region,
        cv2.COLOR_BGR2GRAY
    )



    # Detect edges

    edges = cv2.Canny(
        gray,
        50,
        150
    )



    # Amount of detected object edges

    edge_amount = edges.mean()



    if edge_amount > 25:

        decision = "OBSTACLE DETECTED"


    else:

        decision = "PATH CLEAR"



    print(
        decision,
        "Edge:",
        round(edge_amount,2)
    )



    cv2.rectangle(
        frame,
        (
            int(width*0.25),
            int(height*0.45)
        ),
        (
            int(width*0.75),
            int(height*0.90)
        ),
        (0,255,0),
        2
    )



    cv2.imshow(
        "Robot Vision",
        frame
    )



    if cv2.waitKey(1) == 27:

        break



cv2.destroyAllWindows()