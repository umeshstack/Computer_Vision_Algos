import cv2
import numpy as np

img = cv2.imread("../images/image.jpg",cv2.IMREAD_GRAYSCALE)

if img is None:
    print('Image not found')
else:
    print("Image loaded successfully")
    top,bottom,left,right = 50,50,50,50

    constant = cv2.copyMakeBorder(img,top,bottom,left,right,cv2.BORDER_CONSTANT,value=(0,0,0))
    replicate = cv2.copyMakeBorder(img,top,bottom,left,right,cv2.BORDER_REPLICATE)
    reflect = cv2.copyMakeBorder(img,top,bottom,left,right,cv2.BORDER_REFLECT)

    cv2.imshow("Original", img)
    cv2.imshow("Constant Padding", constant)
    cv2.imshow("Replicate Padding", replicate)
    cv2.imshow("Reflect Padding", reflect)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()



