import matplotlib.pyplot as plt
import cv2
import numpy as np

image=cv2.imread("orange_trump.jpg")
new_image=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

(h, w) = image.shape[:2]

center = (w//2, h//2)

M = cv2.getRotationMatrix2D(center, 45, 1.0) # rotate by 45 degrees

rotated = cv2.warpAffine(image, M, (w, h))
newer_image=cv2.cvtColor(rotated,cv2.COLOR_BGR2RGB)
plt.imshow(newer_image)
plt.title("rotated_image")
plt.show()
brightness_matrix = np.ones(image.shape, dtype="uint8") * 50

brighter = cv2.add(image, brightness_matrix)

brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)

plt.imshow(brighter_rgb)

plt.title("Brighter Image")

plt.show()