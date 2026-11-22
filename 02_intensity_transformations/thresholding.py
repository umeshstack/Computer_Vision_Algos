
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found")

else:
    print("Image loaded successfully")

    threshold_value = 127

    
    ret, binary = cv2.threshold(img,threshold_value,255,cv2.THRESH_BINARY)

   
    cv2.imshow("Original Grayscale Image", img)
    cv2.imshow("Binary Image", binary)

    
    cv2.imwrite("../outputs/threshold.jpg", binary)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
