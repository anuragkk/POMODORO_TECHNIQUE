# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
font = (FONT_NAME, 35, "bold")
WORK_MIN = 1
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
import math

timer = None


# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():

    global reps
    reps = 0
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text="Timer")
    check_marks.config(text="")

# ---------------------------- TIMER MECHANISM ------------------------------- #

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
import time


def count_down(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()


def start_timer():
    global reps
    reps += 1
    check_marks.config(fg="red")
    if reps % 8 == 0:
        count_down(LONG_BREAK_MIN * 60)
        timer_label.config(text="Break", fg=RED)

    elif reps % 2 == 0:
        count_down(SHORT_BREAK_MIN * 60)
        timer_label.config(text="Break", fg=PINK)

    else:
        count_down(WORK_MIN * 60)
        timer_label.config(text="Work", fg=GREEN)
        marks = ""
        work_session = math.floor(reps / 2)
        for _ in range(work_session):
            marks += "✓"
            check_marks.config(text=marks)


# ---------------------------- UI SETUP ------------------------------- #
from tkinter import *

window = Tk()
window.title("AAHA_TAMATAR")
window.config(pady=50, padx=100, highlightthickness=0, bg=YELLOW)

timer_label = Label(text="Timer", font=font, fg=GREEN, highlightthickness=0, bg=YELLOW)
timer_label.grid(row=0, column=1)

canvas = Canvas(height=223, width=200, bg=YELLOW)
image = PhotoImage(file="tomato.png")
canvas.create_image(102, 112, image=image)
timer_text = canvas.create_text(102, 130, text="00:00", fill="white", font=font)
canvas.grid(row=1, column=1)

check_marks = Label(highlightthickness=0, fg=YELLOW)
check_marks.grid(row=3, column=1)

start_button = Button(
    text="Start",
    highlightthickness=0,
    command=start_timer
)
start_button.grid(row=2, column=0)

reset_button = Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_button.grid(row=2, column=2)

window.mainloop()
