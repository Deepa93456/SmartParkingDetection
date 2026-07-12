import cv2

video = cv2.VideoCapture("videos/parking.mp4")

if not video.isOpened():
    print("Cannot open video!")
    exit()

ret, frame = video.read()

if not ret:
    print("Cannot read first frame!")
    exit()

cv2.imshow("Test Window", frame)

print("Window opened. Press any key inside the window...")

cv2.waitKey(0)

cv2.destroyAllWindows()