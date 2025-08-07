import cv2 as cv
from ultralytics import YOLO
import numpy as np
from collections import defaultdict, deque

model = YOLO('yolov8n.pt')

cap = cv.VideoCapture('walkers_high_res.mp4')

# keep track of current Id, nextId,

id_map = {}

next_id = 1 #tracking the center of gravity (centroid)

trail = defaultdict(lambda: deque(maxlen=30))
appear = defaultdict(int)

while True:
    ret, frame = cap.read()

    res = model.track(frame, classes = [0], persist=True, verbose= False, )
    annotated_image = frame.copy()

    if res[0].boxes.id is not None: 
        boxes = res[0].boxes.xyxy.numpy()
        ids = res[0].boxes.id.numpy()

        for box, oid in zip(boxes, ids):
            x1, y1, x2, y2 = map(int, box)
            cx, cy = (x1+x2)//2, (y1 + y2)//2
            appear[oid] +=1

            if appear[oid] >=5 and oid not in id_map: #if the persons is cming consistently in the same id
                id_map[oid] = next_id
                next_id +=1

            if oid in id_map:
                sid = id_map[oid]
                trail[oid].append((cx, cy))
                cv.rectangle(annotated_image, (x1, y1), (x2, y2), (255, 0, 0), 2)
                cv.putText(annotated_image, f'ID: {sid}', (x1, y1-10), cv.FONT_HERSHEY_COMPLEX, 1, (0, 255, 255), 0, 2)
                cv.circle(annotated_image, (cx, cy), 5, (0, 255, 0), -1)

                # Draw trail
                trail_points = list(trail[oid])
                for i in range(1, len(trail_points)):
                    cv.line(annotated_image, trail_points[i-1], trail_points[i], (0, 0, 255), 2)

    cv.imshow("People with Trail", annotated_image)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()               

