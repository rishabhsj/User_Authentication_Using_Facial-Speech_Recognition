from tkinter import *
import tkinter as tk
from PIL import Image, ImageTk
from add_user import adding_user
from del_user import del_user
from recognize import recognize
import pyttsx3

root = Tk()


class user(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        self.frames = {}

        for F in (adminc, finalc):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        self.show_frame(adminc)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()


class adminc(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        root.title('User Authentication - Admin')
        canvas = Canvas(root, width=600, height=500, background="white")
        canvas.grid(columnspan=4, rowspan=7)

        # logo
        logo = Image.open('logouh.png')
        resize_logo = logo.resize((190, 100))
        resize_logo = ImageTk.PhotoImage(resize_logo)
        logo_label = Label(image=resize_logo, background="white")
        logo_label.image = resize_logo
        logo_label.grid(column=1, row=0)

        # Instructions

        instructions = Label(root, text="User Authentication with Facial and Speech \n Recognition using ML and NLP",
                             font=("Arial", 16), fg="Black", background="white")
        instructions.grid(column=1, row=1)

        instructions = Label(root, text="Welcome to Admin Page", font=("Arial", 14), fg="Black", background="white")
        instructions.grid(column=1, row=2)

        # Recognize user button
        rec_img = Image.open('recog_button.png')
        rec_img = ImageTk.PhotoImage(rec_img)
        rec_btn = Button(root, image=rec_img, command=lambda: recognize(), borderwidth=0, backgroun="white")
        rec_btn.grid(column=1, row=3)

        instructions = Button(root, text="user Login", command=lambda: controller.show_frame(finalc),
                              font=("Arial", 14), fg="Grey", background="white")
        instructions.grid(column=1, row=4)

        instructions = Label(root, text="MSc Artificial Intelligence and Robotics", font=("Arial", 14), fg="Grey",
                             background="white")
        instructions.grid(column=1, row=5)

        instructions = Label(root, text="Developed By : Rishabh Jain          Supervisor : Grigorios Skaltsas",
                             font=("Arial", 13), background="white")
        instructions.grid(column=1, row=6)

        friend = pyttsx3.init()
        friend.say("Welcome to the user authentication system - Admin Page")
        friend.runAndWait()


class finalc(tk.Frame):
    def __int__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        root.title('User Authentication')
        canvas = Canvas(root, width=600, height=500, background="white")
        canvas.grid(columnspan=4, rowspan=8)

        # logo
        logo = Image.open('logouh.png')
        resize_logo = logo.resize((190, 100))
        resize_logo = ImageTk.PhotoImage(resize_logo)
        logo_label = Label(image=resize_logo, background="white")
        logo_label.image = resize_logo
        logo_label.grid(column=1, row=0)

        # Instructions
        instructions = Label(root, text="MSc Artificial Intelligence and Robotics", font=("Arial", 14), fg="Grey",
                             background="white")
        instructions.grid(column=1, row=5)

        instructions = Label(root, text="User Authentication with Facial and Speech \n Recognition using ML and NLP",
                             font=("Arial", 16), fg="Black", background="white")
        instructions.grid(column=1, row=1)

        # add user button
        add_img = Image.open('add_button.png')
        add_img = ImageTk.PhotoImage(add_img)
        add_btn = Button(root, image=add_img, command=lambda: adding_user(), borderwidth=0, background="white")
        add_btn.grid(column=1, row=2)

        # delete user button
        del_img = Image.open('del_button.png')
        del_img = ImageTk.PhotoImage(del_img)
        del_btn = Button(root, image=del_img, command=lambda: del_user(), borderwidth=0, backgroun="white")
        del_btn.grid(column=1, row=3)

        # Recognize user button
        rec_img = Image.open('recog_button.png')
        rec_img = ImageTk.PhotoImage(rec_img)
        rec_btn = Button(root, image=rec_img, command=lambda: recognize(), borderwidth=0, backgroun="white")
        rec_btn.grid(column=1, row=4)

        instructions = Label(root, text="Developed By : Rishabh Jain          Supervisor : Grigorios Skaltsas",
                             font=("Arial", 13), background="white")
        instructions.grid(column=1, row=6)

        friend = pyttsx3.init()
        friend.say("Welcome to the user authentication system")
        friend.runAndWait()


app = user()
app.mainloop()
