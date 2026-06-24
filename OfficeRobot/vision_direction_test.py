from vision.camera import get_frame

import cv2



print("Vision direction test started")



while True:


    frame = get_frame()


    if frame is None:

        break



    height, width, _ = frame.shape



    # Bottom portion where the robot drives

    area = frame[
        int(height * 0.45):int(height * 0.90),
        :
    ]



    zone_width = width // 3



    left = area[:, :zone_width]

    center = area[:, zone_width:zone_width*2]

    right = area[:, zone_width*2:]



    def obstacle_score(zone):

        gray = cv2.cvtColor(
            zone,
            cv2.COLOR_BGR2GRAY
        )

        edges = cv2.Canny(
            gray,
            50,
            150
        )

        return edges.mean()



    left_score = obstacle_score(left)

    center_score = obstacle_score(center)

    right_score = obstacle_score(right)



    print(
        "LEFT:",
        round(left_score,1),
        "CENTER:",
        round(center_score,1),
        "RIGHT:",
        round(right_score,1)
    )



    if center_score > 25:


        if left_score < right_score:

            decision = "TURN_LEFT"

        else:

            decision = "TURN_RIGHT"


    else:

        decision = "MOVE_FORWARD"



    print(
        "DECISION:",
        decision
    )



    cv2.imshow(
        "Robot Vision",
        frame
    )



    if cv2.waitKey(1) == 27:

        break



cv2.destroyAllWindows()