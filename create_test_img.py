import cv2
import numpy as np

# Create a green image (Healthy)
img = np.zeros((100, 100, 3), dtype=np.uint8)
img[:,:,1] = 200 # Green
cv2.imwrite("test_image.png", img)
print("Created test_image.png")
