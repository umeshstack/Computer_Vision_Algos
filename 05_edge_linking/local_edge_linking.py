import cv2
import numpy as np

img = cv2.imread("../images/image.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image not found!")
    exit()

# Calculate edge strength with Sobel filters
sobel_x = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
edge_strength = cv2.magnitude(sobel_x, sobel_y)
edge_strength = cv2.normalize(
    edge_strength, None, 0, 255, cv2.NORM_MINMAX
).astype(np.uint8)

# Keep strong edges and use weaker edges only when connected to them
low_threshold = 50
high_threshold = 100
weak_edges = edge_strength >= low_threshold
linked_edges = edge_strength >= high_threshold

# Start from every strong edge pixel and follow its 8-connected neighbors
rows, columns = img.shape
edge_stack = [tuple(point) for point in np.argwhere(linked_edges)]
neighbors = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),            (0, 1),
    (1, -1),  (1, 0),   (1, 1),
]

while edge_stack:
    row, column = edge_stack.pop()

    for row_offset, column_offset in neighbors:
        neighbor_row = row + row_offset
        neighbor_column = column + column_offset

        inside_image = (
            0 <= neighbor_row < rows
            and 0 <= neighbor_column < columns
        )

        if inside_image and weak_edges[neighbor_row, neighbor_column]:
            if not linked_edges[neighbor_row, neighbor_column]:
                linked_edges[neighbor_row, neighbor_column] = True
                edge_stack.append((neighbor_row, neighbor_column))

edge_linked = linked_edges.astype(np.uint8) * 255

cv2.imshow("Original Image", img)
cv2.imshow("Edge Strength", edge_strength)
cv2.imshow("Locally Linked Edges", edge_linked)

cv2.imwrite("../outputs/edge_linked.jpg", edge_linked)

cv2.waitKey(0)
cv2.destroyAllWindows()
