import cv2 as cv

img = cv.imread('first.jpeg')
if img is None:
    print("Error: Image 'first.jpeg' not found or could not be loaded.")
    exit(1)

# show the image
cv.imshow('My First Image', img)
cv.waitKey(0)
cv.destroyAllWindows()