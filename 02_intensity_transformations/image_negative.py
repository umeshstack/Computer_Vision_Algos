import cv2

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1] 

img = cv2.imread("../images/image.jpg" , cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found")

else:
    print("Image loaded successfully")

    negative = 255 - img

    cv2.imshow("Original Image", img)
    cv2.imshow("Negative Image", negative)

    cv2.imwrite("../outputs/negative.jpg", negative)

    cv2.waitKey(0)
    cv2.destroyAllWindows();