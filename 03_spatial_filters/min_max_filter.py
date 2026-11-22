
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

kernel = np.ones((3, 3), np.uint8)


minimum = cv2.erode(img, kernel)

maximum = cv2.dilate(img, kernel)

cv2.imshow("Original Image", img)
cv2.imshow("Minimum Filter", minimum)
cv2.imshow("Maximum Filter", maximum)


cv2.imwrite("../outputs/minimum_filter.jpg", minimum)
cv2.imwrite("../outputs/maximum_filter.jpg", maximum)

cv2.waitKey(0)
cv2.destroyAllWindows()
