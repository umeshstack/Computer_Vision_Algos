
import cv2
import numpy as np

# Read grayscale image
img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

# Add salt-and-pepper noise
noisy = img.copy()

noise = np.random.random(img.shape)

noisy[noise < 0.05] = 0
noisy[noise > 0.95] = 255

# Apply median filter
median = cv2.medianBlur(noisy, 3)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Noisy Image", noisy)
cv2.imshow("Median Filter", median)

# Save output
cv2.imwrite("../outputs/noisy_image.jpg", noisy)
cv2.imwrite("../outputs/median_filtered.jpg", median)

cv2.waitKey(0)
cv2.destroyAllWindows()
