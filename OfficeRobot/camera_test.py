import cv2


print("Starting Logitech camera")


camera = cv2.VideoCapture(1)


if not camera.isOpened():

    print("Could not open Logitech webcam")

    exit()


print("Logitech webcam connected")



while True:


    success, frame = camera.read()


    if not success:

        print("Failed to read camera")

        break



    cv2.imshow(
        "mBot Camera",
        frame
    )



    key = cv2.waitKey(1)


    if key == 27:

        break



camera.release()

cv2.destroyAllWindows()