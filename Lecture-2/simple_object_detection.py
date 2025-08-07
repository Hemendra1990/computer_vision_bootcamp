import cv2 as cv
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

image = cv.imread("first.jpeg")

results = model(image)

annotated_image = results[0].plot()
cv.imshow("Annotated Image", annotated_image)
cv.waitKey(0)
cv.destroyAllWindows()