import cv2 as cv
from ultralytics import YOLO

cap = cv.VideoCapture('file-name')

model = YOLO('yolov8n.pt')

while True:
    ret, frame = cap.read()

    results = model(frame)

    # results = model(frame, classes=[0]) # detect only people

    annotated_frame = results[0].plot()

    cv.imshow("Annotated Videpo", annotated_frame)

    if cv.waitKey(1) & 0xFF == ord("q"): # ord-> Ordinary Key
        break

cap.release()
cv.destroyAllWindows()
