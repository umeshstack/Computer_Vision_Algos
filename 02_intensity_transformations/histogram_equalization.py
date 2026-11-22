
import cv2
import numpy as np

# Read image in grayscale
img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found")
    exit()

# Apply histogram equalization
equalized = cv2.equalizeHist(img)

# Display original and equalized images
cv2.imshow("Original Image", img)
cv2.imshow("Histogram Equalized Image", equalized)

# Save result
cv2.imwrite("../outputs/equalized_image.jpg", equalized)

cv2.waitKey(0)
cv2.destroyAllWindows()
