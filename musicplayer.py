from tkinter import *
from tkinter import messagebox
import tkinter as tk

GUI = Tk()
GUI.config(background="lightblue")
GUI.title("Quiz Game")
GUI.geometry("500x400")

load_button = tk.Button(GUI, text="Load", width=12, highlightbackground="white", fg="navy", font=("Arial", 14))
load_button.place(x=100, y=100)

play_button = tk.Button(GUI, text="Play ⏸", width=12, highlightbackground="white", fg="navy", font=("Arial", 14))
play_button.place(x=100, y=150)

stop_button = tk.Button(GUI, text="Stop ⏹", width=12, highlightbackground="white", fg="navy", font=("Arial", 14))
stop_button.place(x=100, y=200)

prev_button = tk.Button(GUI, text="Prev ⏮", width=12, highlightbackground="white", fg="navy", font=("Arial", 14))
prev_button.place(x=250, y=100)

pause_button = tk.Button(GUI, text="Pause ▶️", width=12, highlightbackground="white", fg="navy", font=("Arial", 14))
pause_button.place(x=250, y=150)

next_button = tk.Button(GUI, text="Next ⏭", width=12, highlightbackground="white", fg="navy", font=("Arial", 14))
next_button.place(x=250, y=200)

volume = Label(GUI, text="Volume",bg="lightblue", fg="navy",font=("Arial", 20, "bold"))
volume.place(x=205, y=260)

size=Scale(GUI,from_=1, to=100, orient = HORIZONTAL)
size.place(x=205, y=300) 

GUI.mainloop()
