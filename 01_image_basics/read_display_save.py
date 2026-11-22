import cv2

import numpy as np

img = cv2.imread("../images/image.jpg")

if img is None:
    print('Image not found')
else:
    print('Image loaded Successfully')

print("Shape:", img.shape)
print("Size:", img.size)
print("Data type:", img.dtype)
print("Dimensions:", img.ndim)

cv2.imshow("Original Image", img)

cv2.imwrite("../outputs/output.jpg", img)


cv2.waitKey(10000)

cv2.destroyAllWindows()