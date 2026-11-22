
import cv2
import numpy as np

# Read grayscale image
img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

# Calculate Laplacian
laplacian = cv2.Laplacian(
    img,
    cv2.CV_64F,
    ksize=1
)

# Sharpen original image
sharpened = img.astype(np.float64) - laplacian

# Keep pixel values between 0 and 255
sharpened = np.clip(sharpened, 0, 255)

# Convert to 8-bit image
sharpened = sharpened.astype(np.uint8)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Laplacian", cv2.convertScaleAbs(laplacian))
cv2.imshow("Sharpened Image", sharpened)

# Save sharpened image
cv2.imwrite("../outputs/laplacian_sharpened.jpg", sharpened)

cv2.waitKey(0)
cv2.destroyAllWindows()
