
import cv2
import numpy as np

img = cv2.imread("../images/unclipped.jpg")

if img is None:
    print("Image not found")

else:
    print("Image loaded successfully")

    low = 100
    high = 150

   
    clipped = np.clip(img, low, high)

    
    cv2.imshow("Original Image", img)
    cv2.imshow("Clipped Image", clipped)

    
    cv2.imwrite("../outputs/clipped.jpg", clipped)

    
    cv2.waitKey(0)
    cv2.destroyAllWindows()
