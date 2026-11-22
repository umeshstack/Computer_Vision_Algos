
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

laplacian = cv2.Laplacian(
    img,
    cv2.CV_64F,
    ksize=1
)

laplacian_abs = cv2.convertScaleAbs(laplacian)

cv2.imshow("Original Image", img)
cv2.imshow("Laplacian Edge Detection", laplacian_abs)

cv2.imwrite("../outputs/laplacian_edges.jpg", laplacian_abs)

cv2.waitKey(0)
cv2.destroyAllWindows()
