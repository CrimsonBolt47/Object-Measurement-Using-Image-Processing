import numpy as np
import glob
import matplotlib.pyplot as plt
import skimage.color
import skimage.filters
import cv2

image = cv2.imread("000.jpg")
grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred_image = skimage.filters.gaussian(grayscale, sigma=1.0)
import matplotlib.pyplot as plt

plt.imshow(image) # Original Image
plt.imshow(grayscale, cmap="gray")
plt.imshow(blurred_image,cmap="gray")