import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

# Detect edge pixels before looking for line segments across the whole image
edges = cv2.Canny(img, 50, 150)

# The Hough transform links edge points that support the same line globally
lines = cv2.HoughLinesP(
    edges,
    rho=1,
    theta=np.pi / 180,
    threshold=40,
    minLineLength=30,
    maxLineGap=10,
)

global_linked = np.zeros_like(img)

if lines is not None:
    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(global_linked, (x1, y1), (x2, y2), 255, 1)

cv2.imshow("Canny Edges", edges)
cv2.imshow("Global Edge Linking - Hough Transform", global_linked)

cv2.imwrite("../outputs/global_edge_linked.jpg", global_linked)

cv2.waitKey(0)
cv2.destroyAllWindows()
