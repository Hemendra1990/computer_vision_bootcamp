import cv2 as cv

img1 = cv.imread('first.jpeg')

cv.imshow('The Original', img1)
cv.waitKey(0)