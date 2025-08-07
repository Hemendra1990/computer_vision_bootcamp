import cv2 as cv


img = cv.imread('first.jpeg')
if img is None:
    print("Error: Image 'first.jpeg' not found or could not be loaded.")
    exit(1)

#Resizing
img_resized = cv.resize(img, (500, 500))
# Gray Scale
img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
#blurring
img_blurred = cv.GaussianBlur(img, (5, 5), 0)
# edge detection
edges = cv.Canny(img, 100, 200)

cv.imshow('The Original', img)
cv.imshow('Resized Image', img_resized)
cv.imshow('Gray Image', img_gray)
cv.imshow('Blurred Image', img_blurred)
cv.imshow('Edges', edges)
cv.waitKey(0)
cv.destroyAllWindows()