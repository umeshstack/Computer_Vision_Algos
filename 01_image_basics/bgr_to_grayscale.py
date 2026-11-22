import cv2

import numpy as np

img = cv2.imread("../images/image.jpg")

if img is None:
    print('Image not found')
else:
    print('Image loaded Successfully')

    gray = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY)

    print("Original shape:", img.shape)
    print("Grayscale shape:", gray.shape)

    cv2.imshow("Original Color Image", img)
    cv2.imshow("Grayscale Image", gray)

    cv2.imwrite("../outputs/grayscale.jpg", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()