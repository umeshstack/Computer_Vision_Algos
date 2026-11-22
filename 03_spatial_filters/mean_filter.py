
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg")
if img is None:
    raise FileNotFoundError("Check image.jpg path")

kernal = np.ones((3,3),np.float32)/9

averaged = cv2.filter2D(img,-1,kernal)

#averaged = cv2.blur(img, (3, 3))


cv2.imshow("Original", img)
cv2.imshow("3x3 Averaging Filter", averaged)

cv2.imwrite("../outputs/averaged.jpg", averaged)

cv2.waitKey(0)
cv2.destroyAllWindows()