
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found")

else:
    print("Image loaded successfully")

    
    for bit in range(8):
        plane = ((img >> bit) & 1) * 255
        plane = plane.astype(np.uint8)
        cv2.imshow("Bit Plane " + str(bit), plane)

        # cv2.imwrite("bit_plane_" + str(bit) + ".png", plane)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
