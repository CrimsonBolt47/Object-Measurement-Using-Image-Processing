from tkinter import *
from PIL import ImageTk, Image
from tkinter import filedialog
import cv2
import os
import matplotlib.image as mpimg
import numpy as np
import matplotlib.pyplot as plt
import math
import skimage.exposure

root = Tk()
def open():
    global my_image
    root.filename = filedialog.askopenfilename(initialdir = "E:\MINI--PROJECT\FINALLLLLLLLL", title = "Select a file", filetypes = (("all files", "*.*"),("png files", "*.png")))
    my_label = Label(root, text = root.filename).pack()
    image = cv2.imread(root.filename)
    image = cv2.resize(image,(600,650))
    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred_image = skimage.filters.gaussian(grayscale, sigma=1.0)
    plt.imshow(image) # Original Image
    plt.imshow(grayscale, cmap="gray")
    plt.imshow(blurred_image,cmap="gray")
    histogram, bin_edges = np.histogram(blurred_image, bins=256, range=(0.0, 1.0))

    fig, ax = plt.subplots()
    plt.plot(bin_edges[0:-1], histogram)
    plt.title("Grayscale Histogram")
    plt.xlabel("grayscale value")
    plt.ylabel("pixels")
    plt.xlim(0, 1.0)
    t = skimage.filters.threshold_otsu(blurred_image)
    print("Found automatic threshold t = {}.".format(t))
    #t=0.4

    binary_mask = blurred_image < t
    mpimg.imsave("OTSU/valve 3/Binary.png",binary_mask,cmap="gray")
    plt.imshow(blurred_image)

    fig, ax = plt.subplots()

    #plt.imshow(binary_mask, cmap="gray")

    binary=cv2.imread("OTSU/valve 3/Binary.png",0)
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    image_copy = image.copy()
    cv2.drawContours(image_copy, contours, -1, (0, 255, 0), 2)
    sorted_contours= sorted(contours, key=cv2.contourArea, reverse= True)
    cnt = sorted_contours[1]
    x,y,w,h = cv2.boundingRect(cnt)
    img = cv2.drawContours(image,[cnt],0,(255,255,0),2)
    img = cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
    print(x,"  ",y,"  ",w,"  ",h)

    rect = cv2.minAreaRect(cnt)
    box = cv2.boxPoints(rect)
    box = np.int0(box)

    wcm0=(math.dist(box[0],box[1])*0.0264583333)
    lcm0=(math.dist(box[1],box[2])*0.0264583333)
    lcm=round(lcm0,3)
    wcm=round(wcm0,3)

    print(x)
    print(y)

    if(x>=0 or x<=260):
        x=60
        y=30

    cv2.putText(img, "Width : {} cm".format(round(wcm, 2)), (int(x - 50), int(y + 350)), cv2.FONT_HERSHEY_PLAIN, 2, (100, 200, 0), 1)
    cv2.putText(img, "Lenght : {} cm".format(round(lcm, 2)), (int(x - 50), int(y +380)), cv2.FONT_HERSHEY_PLAIN, 2, (100, 200, 0), 1)

    plt.imshow(img)
    print("Width : ",math.dist(box[0],box[1]))
    print("Length : ",math.dist(box[1],box[2]))
    print("Width : ",wcm,"cm")
    print("Length : ",lcm,"cm")
    leng=lcm
    wid=wcm

    cv2.imwrite("OTSU/valve 3/Result_Img.jpg",img)  

    my_image = ImageTk.PhotoImage(Image.open("OTSU/valve 3/Result_Img.jpg"))
    my_image_label = Label(image = my_image).pack()
my_btn = Button(root, text = "Open an Image", command = open).pack()
root.mainloop()