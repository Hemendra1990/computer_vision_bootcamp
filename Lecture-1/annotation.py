import cv2 as cv
import numpy as np

canvas = np.zeros((500, 500, 3), dtype=np.uint8)

cv.line(canvas, (50, 50), (450, 450), (255, 0, 0), 5)

cv.rectangle(canvas, (100, 100), (400, 400), (0, 255, 0), 3)

cv.putText(canvas, 'Hemendra Sethi', (150, 250), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

cv.imshow('Canvas with Line', canvas)
cv.waitKey(0)
cv.destroyAllWindows()