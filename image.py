import tkinter as tk
from tkinter import PhotoImage
def open_image():
    image_path="image.jpg"
    img=PhotoImage(file=image_path)
    canvas.create_image(0,0,anchor=tk.NW,image=img)
win=tk.Tk()
win.title("Image Example")
b1=tk.Button(win,text="open img",command=open_image)
b1.pack()
win.mainloop()
