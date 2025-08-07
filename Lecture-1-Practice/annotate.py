import cv2 as cv

# read the image
img = cv.imread('first.jpeg')

# write text on the image to annotate
img = cv.putText(img, "Hemendra Sethi", (50, 50), cv.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

# draw a rectangle around the text
img = cv.rectangle(img, (40, 30), (300, 70), (0, 255, 0), 2)

# display the annotated image
cv.imshow('Annotated Image', img)
cv.waitKey(0)
cv.destroyAllWindows()