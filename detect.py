import cv2
from ultralytics import YOLO
import json

# Load YOLO model
model = YOLO("yolov8n.pt")

# Video source
video = cv2.VideoCapture("videos/parking.mp4")

if not video.isOpened():
    print("Error: Cannot open video")
    exit()

# Video properties
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(video.get(cv2.CAP_PROP_FPS))

# Output video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter(
    "output.mp4",
    fourcc,
    fps,
    (width, height)
)


# Parking slot coordinates
# Change these later according to your parking area
parking_slots = [
    (50, 50, 120, 60),
    (200, 50, 120, 60),
    (350, 50, 120, 60),
    (500, 50, 120, 60),
    (650, 50, 120, 60)
]


while True:

    ret, frame = video.read()

    if not ret:
        break


    # YOLO vehicle detection
    results = model(frame)

    vehicle_boxes = []


    for result in results:

        for box in result.boxes:

            cls = int(box.cls[0])

            # Vehicle classes:
            # car = 2
            # motorcycle = 3
            # bus = 5
            # truck = 7

            if cls in [2, 3, 5, 7]:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                vehicle_boxes.append(
                    (x1, y1, x2, y2)
                )


                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (255, 0, 0),
                    2
                )


    occupied = 0


    # Check parking slots

    for x, y, w, h in parking_slots:

        occupied_slot = False


        for x1, y1, x2, y2 in vehicle_boxes:


            overlap_x = max(
                0,
                min(x+w, x2) - max(x, x1)
            )

            overlap_y = max(
                0,
                min(y+h, y2) - max(y, y1)
            )


            overlap_area = overlap_x * overlap_y
            slot_area = w * h


            if slot_area > 0:

                if (overlap_area / slot_area) > 0.15:
                    occupied_slot = True
                    break



        if occupied_slot:

            color = (0,0,255)
            occupied += 1

        else:

            color = (0,255,0)



        cv2.rectangle(
            frame,
            (x,y),
            (x+w,y+h),
            color,
            3
        )



    # Parking statistics

    total = len(parking_slots)

    available = total - occupied


    percentage = 0

    if total > 0:
        percentage = int(
            (occupied / total) * 100
        )


    parking_data = {

        "total": total,
        "occupied": occupied,
        "available": available,
        "percentage": percentage

    }


    # Save dashboard data

    with open(
        "parking_data.json",
        "w"
    ) as file:

        json.dump(
            parking_data,
            file
        )



    # Display information

    cv2.putText(
        frame,
        f"Total Slots: {total}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )


    cv2.putText(
        frame,
        f"Occupied: {occupied}",
        (20,80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )


    cv2.putText(
        frame,
        f"Available: {available}",
        (20,120),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )


    out.write(frame)


    cv2.imshow(
        "Smart Parking Detection",
        frame
    )


    if cv2.waitKey(1) & 0xFF == ord("q"):
        break



video.release()
out.release()

cv2.destroyAllWindows()