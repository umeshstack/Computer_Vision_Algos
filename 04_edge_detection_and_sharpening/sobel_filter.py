import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

sobel_x = cv2.Sobel(img,cv2.CV_64F,1,0,ksize=3)
sobel_y = cv2.Sobel(img,cv2.CV_64F,0,1,ksize=3)

# Calculate gradient magnitude
magnitude = np.sqrt(sobel_x**2 + sobel_y**2)

# Convert results to 8-bit images
sobel_x = cv2.convertScaleAbs(sobel_x)
sobel_y = cv2.convertScaleAbs(sobel_y)
magnitude = cv2.convertScaleAbs(magnitude)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Sobel X - Vertical Edges", sobel_x)
cv2.imshow("Sobel Y - Horizontal Edges", sobel_y)
cv2.imshow("Sobel Magnitude", magnitude)

# Save results
cv2.imwrite("../outputs/sobel_x.jpg", sobel_x)
cv2.imwrite("../outputs/sobel_y.jpg", sobel_y)
cv2.imwrite("../outputs/sobel_magnitude.jpg", magnitude)

cv2.waitKey(0)
cv2.destroyAllWindows()
