from tkinter import *
from PIL import Image, ImageTk
from recognize import recognize
import pyttsx3

root = Tk()
root.title('User Authentication')
canvas = Canvas(root, width=600, height=500, background="white")
canvas.grid(columnspan=4, rowspan=8)

#logo
logo = Image.open('logouh.png')
resize_logo = logo.resize((190,100))
resize_logo = ImageTk.PhotoImage(resize_logo)
logo_label = Label(image=resize_logo, background="white")
logo_label.image = resize_logo
logo_label.grid(column=1, row=0)

#Instructions
instructions = Label(root, text="MSc Artificial Intelligence and Robotics", font=("Arial", 14), fg="Grey", background="white")
instructions.grid(column=1, row=5)

instructions = Label(root, text="User Authentication with Facial and Speech \n Recognition using ML and NLP", font=("Arial", 16), fg="Black", background="white")
instructions.grid(column=1, row=1)


#Recognize user button
rec_img = Image.open('recog_button.png')
rec_img = ImageTk.PhotoImage(rec_img)
rec_btn = Button(root, image=rec_img, command=lambda:recognize(), borderwidth=0, backgroun="white")
rec_btn.grid(column=1, row=4)

instructions = Label(root, text="Developed By : Rishabh Jain          Supervisor : Grigorios Skaltsas", font=("Arial", 13), background="white")
instructions.grid(column=1, row=6)

friend = pyttsx3.init()
friend.say("Welcome to the user authentication system")
friend.runAndWait()

root.mainloop()
