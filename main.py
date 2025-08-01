# doing things image  manipulation: RGB, greyscale, cropping
import matplotlib.pyplot as plt
import cv2

image=cv2.imread("orange_trump.jpg")
new_image=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(new_image)
plt.title("RGB")
plt.show()

olden_days_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(olden_days_image)
plt.title("GRAY")
plt.show()

cropped_up=image[100:300,200:400]
new_name=cv2.cvtColor(cropped_up,cv2.COLOR_BGR2RGB)
plt.imshow(new_name)
plt.title("cropped image")
plt.show()