import cv2 as cv

# read the image
img = cv.imread('first.jpeg')
if img is None:
    print("Error: Image 'first.jpeg' not found or could not be loaded.")
    exit(1)

# Resizing
imgResize = cv.resize(img, (500, 500), img)
cv.imshow('Resized Image', imgResize)

imgGray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray Image', imgGray)

# Blurring
imgBlur = cv.GaussianBlur(img, (5, 5), 0)   
cv.imshow('Blurred Image', imgBlur)


cv.waitKey(0)
cv.destroyAllWindows()

