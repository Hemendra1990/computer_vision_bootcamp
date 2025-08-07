

import cv2 as cv
from ultralytics import YOLO
import numpy as np

model = YOLO('yolov8n.pt')

cap = cv.VideoCapture('bottoles.mp4')


#Let's create a id for storing ids

unique_ids = set()

while True:
    ret, frame = cap.read()

    #persist=True, that means whnen the object is moving we should always keep the same id

    results = model.track(frame, classes=[39], persist=True) # read only specific object in our case bottles here, 39 is bottle in YOLO

    annotated_frame = results[0].plot()

    # if theere are no items then we dont have to doanythinhg
    if results[0].boxes and results[0].boxes.id is not None:
        ids = results[0].boxes.id.numpy(0) # here we need to import the numpy
        for oid in ids:
            unique_ids.add(oid)
        
        cv.putText(annotated_frame, f"Count {len(unique_ids)}", 2, cv.FONT_HERSHEY_COMPLEX, 1, (0, 255, 255), 0, 2)
        cv.imshow("Object tracking", annotated_frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv.destroyAllWindows()