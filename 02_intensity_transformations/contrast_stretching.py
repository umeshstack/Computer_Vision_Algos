
import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Error: Image not found!")
    exit()

r_min = np.min(img)
r_max = np.max(img)

new_min = 0
new_max = 255


if r_max == r_min:
    stretched = img.copy()
else:
    stretched = (
        (img.astype(np.float32) - r_min)
        * (new_max - new_min)
        / (r_max - r_min)
        + new_min
    )

    # Keep values within 0-255
    stretched = np.clip(stretched, 0, 255)

    stretched = stretched.astype(np.uint8)


cv2.imshow("Original Image", img)
cv2.imshow("Contrast Stretched Image", stretched)


print("Original minimum:", r_min)
print("Original maximum:", r_max)
print("New minimum:", np.min(stretched))
print("New maximum:", np.max(stretched))


cv2.imwrite("../outputs/contrast_stretched.jpg", stretched)

cv2.waitKey(0)
cv2.destroyAllWindows()
