
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg")
if img is None:
    raise FileNotFoundError("Check image.jpg path")

weighted_kernal = np.array([ [1, 2, 1], [2, 4, 2], [1, 2, 1]],np.float32)/16

averaged = cv2.filter2D(img,-1,weighted_kernal)



cv2.imshow("Original", img)
cv2.imshow("3x3 Averaging Filter", averaged)

cv2.imwrite("../outputs/weighted_averaged.jpg", averaged)

cv2.waitKey(0)
cv2.destroyAllWindows()