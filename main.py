import tkinter as tk
from tkinter import Toplevel, messagebox
from PIL import Image, ImageTk

def open_image_window():
    messagebox.showinfo("Opening Image", "Loading image in a new window....")

    top=Toplevel(root) 
    top.title("Image Viewer")
    top.geometry("300x300")
    
    img=Image.open("images.jpeg")
    img=img.resize((200,200))
    photo=ImageTk.PhotoImage(img)
               
    img_label=tk.Label(top,image=photo) 
    img_label.image=photo
    img_label.pack(pady=28)

    tk.Button(top,text="close", command=top.destroy).pack()

root=tk.Tk()
root.title("Gallery")
root.geometry("300x300")
tk.Label(root,text="Gallery",font=("Arial",16)).pack(pady=20)
tk.Button(root, text="View Image", command=open_image_window).pack()
root.mainloop()