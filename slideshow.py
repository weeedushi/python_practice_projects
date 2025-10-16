from itertools import cycle
from PIL import Image, ImageTk
import time
import tkinter as tk

root= tk.Tk()
root.title("Image Slideshow Viewer")

#List of Image Path
image_paths = [
    r"F:\mmy fon\WhatsApp Images\IMG-20201215-WA0094.jpg",
    r"F:\mmy fon\WhatsApp Images\20210322_161405.jpg",
    r"F:\mmy fon\WhatsApp Images\IMG-20191116-WA0073.jpg",
    r"F:\kingston pd\papa fon\20200803_184614.jpg"
]

#resize the images to 1080x1080
image_size=(1080,1080)
images=[Image.open(path).resize(image_size) for path in image_paths]
photo_images=[ImageTk.PhotoImage(image) for image in images]

label = tk.Label(root)
label.pack()

def update_image():
    for photo_image in photo_images:
        label.config(image=photo_image)
        label.update()
        time.sleep(3)

slideshow = cycle(photo_images)

def start_slideshow():
    for _ in range(len(image_paths)):
        update_image()

play_button= tk.Button(root, text='Play Slideshow', command=start_slideshow)
play_button.pack()

root.mainloop()