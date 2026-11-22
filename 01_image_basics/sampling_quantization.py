import cv2
import numpy as np

img = cv2.imread('../images/image.jpg', 0)

# Reduce resolution by half
sampled = img[::2, ::2]


# Quantization into 4 intensity levels
levels = 4

quantized = (img // (256 // levels)) * (256 // levels)
quantized = quantized.astype(np.uint8)


cv2.imshow("Original Image", img)
cv2.imshow("Sampled Image", sampled)
cv2.imshow("Quantized Image", quantized)

cv2.waitKey(0)
cv2.destroyAllWindows()