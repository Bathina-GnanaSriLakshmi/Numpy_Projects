import numpy as np
from PIL import Image
path = input("Enter input path: ")
img = Image.open(path)
img_arr = np.array(img)
def gray_scale_conversion(img_arr):
    gray_arr = 0.299*img_arr[:,:,0]+0.587 *img_arr[:,:,1]+0.114*img_arr[:,:,2].astype(np.uint8)
    gray_image = Image.fromarray(gray_arr)
    gray_image.show() 

def increase_brightness(img_arr):
    value = int(input("Enter amount of brightness: "))
    inc_bright = np.clip(img_arr.astype(np.int16) + value,0,255)
    inc_bright = inc_bright.astype(np.uint8)
    change1 = Image.fromarray(inc_bright)
    change1.show()

def decrease_brightness(img_arr):
    value = int(input("Enter amount of brightness: "))
    dec_bright = np.clip(img_arr.astype(np.int16) - value,0,255)
    dec_bright = dec_bright.astype(np.uint8)
    change2 = Image.fromarray(dec_bright)
    change2.show()

def flip_image(img_arr):
    change = img_arr[:,::-1]
    flip = Image.fromarray(change)
    flip.show()

def negative_image(img_arr):
    negative = 255 - img_arr
    negative = negative.astype(np.uint8)
    img = Image.fromarray(negative)
    img.show()

def rotate_image(img_arr):
    rotated = np.rot90(img_arr)
    img = Image.fromarray(rotated)
    img.show()

def crop_image(img_arr):
    cropped = img_arr[100:300, 100:300]
    img = Image.fromarray(cropped)
    img.show()

def edge_detection(img_arr):
    kernel = np.array([[-1,-1,-1],
                       [-1, 8,-1],
                       [-1,-1,-1]])
    h, w, c = img_arr.shape
    result = np.zeros((h-2, w-2, c))
    for i in range(h-2):
        for j in range(w-2):
            for k in range(c):
                region = img_arr[i:i+3, j:j+3, k]
                result[i,j,k] = np.sum(region * kernel)
    result = np.clip(result, 0, 255).astype(np.uint8)
    img = Image.fromarray(result)
    img.show()

def sharpen_image(img_arr):
    kernel = np.array([[0,-1,0],
                       [-1,5,-1],
                       [0,-1,0]])
    h, w, c = img_arr.shape
    result = np.zeros((h-2, w-2, c))
    for i in range(h-2):
        for j in range(w-2):
            for k in range(c):
                region = img_arr[i:i+3, j:j+3, k]
                result[i,j,k] = np.sum(region * kernel)
    result = np.clip(result, 0, 255).astype(np.uint8)
    img = Image.fromarray(result)
    img.show()

def threshold_image(img_arr):
    threshold = int(input("Enter threshold value: "))
    gray = np.mean(img_arr, axis=2)
    binary = np.where(gray > threshold, 255, 0)
    img = Image.fromarray(binary.astype(np.uint8))
    img.show()

def adjust_contrast(img_arr):
    factor = float(input("Enter contrast factor: "))
    contrast = np.clip(img_arr * factor, 0, 255)
    img = Image.fromarray(contrast.astype(np.uint8))
    img.show()

print("MENU: ")
print("1.Gray Scale Conversion")
print("2.Increase Brightness")
print("3.Decrease Brightness")
print("4.Flip Image")
print("5.Negative Image")
print("6.Rotate Image")
print("7.Crop Image")
print("8.Edge Detection")
print("9.Sharpen Image")
print("10.Threshold Image")
print("11.Adjust Contrast")
print("12.Exit")
choice = 1
while choice != 12:
    choice = int(input("Enter choice: "))
    if choice == 1:
        gray_scale_conversion(img_arr)
    elif choice == 2:
        increase_brightness(img_arr)
    elif choice == 3:
        decrease_brightness(img_arr)
    elif choice == 4:
        flip_image(img_arr)
    elif choice == 5:
        negative_image(img_arr)
    elif choice == 6:
        rotate_image(img_arr)
    elif choice == 7:
        crop_image(img_arr)
    elif choice == 8:
        edge_detection(img_arr)
    elif choice == 9:
        sharpen_image(img_arr)
    elif choice == 10:
        threshold_image(img_arr)
    elif choice == 11:
        adjust_contrast(img_arr)
    elif choice == 12:
        exit()
    else:
        print("Invalid Input! Enter valid Input")