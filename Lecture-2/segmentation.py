import cv2 as cv
from ultralytics import YOLO
import numpy as np

model = YOLO('yolov8n-seg.pt')
cap = cv.VideoCapture('street.mp4')

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.track(source=frame, persist=True, classes=[0], verbose=False)  # Use the segmentation model with tracking

    for r in results:
        annotated_frame = frame.copy()
        if r.masks is not None and r.boxes is not None and r.boxes.id is not None:
            masks = r.masks.numpy()
            boxes = r.boxes.xyxy.numpy()
            ids = r.boxes.id.numpy()

            for i, mask in enumerate(masks):
                person_id = ids[i]
                x1, y1, x2, y2 = boxes[i]
                mask_resized = cv.resize(mask.astype(np.uint8)*255, (x2 - x1, y2 - y1))


    # Display the annotated frame
    cv.imshow("Segmented Frame", annotated_frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break
