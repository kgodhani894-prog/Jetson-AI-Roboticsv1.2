from vision.camera import get_frame

import cv2



print("Vision test started")



while True:


    frame = get_frame()


    if frame is None:

        print("No frame")

        break



    cv2.imshow(
        "Robot Vision",
        frame
    )



    key = cv2.waitKey(1)


    if key == 27:

        break



cv2.destroyAllWindows()