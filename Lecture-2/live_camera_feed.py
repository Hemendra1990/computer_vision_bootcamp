import cv2 as cv
from ultralytics import YOLO

cap = cv.VideoCapture(0) #Capture from the camera

model = YOLO('yolov8n.pt')

while True:
    ret, frame = cap.read()

    #
    results = model(frame)

    #Create annotated frame
    annotated_image = results[0].plot()
    cv.imshow('Annotated Image', annotated_image)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()
