import math
from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 10
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- #

def reset():

    window.after_cancel(timer)
    canvas.itemconfig(count_txt, text="00:00")
    title.config(text="Timer",fg = PINK)
    check_mark.config(text="")
    global reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        count_down(long_break_sec)
        title.config(text="Long Break", bg=YELLOW, fg=GREEN, font=(FONT_NAME, 50,))
    elif reps % 2 == 0:
        count_down(short_break_sec)
        title.config(text="Break",bg=YELLOW,fg=PINK,font = (FONT_NAME,50,))
    else:
        count_down(work_sec)
        title.config(text="Work", bg=YELLOW, fg=RED, font=(FONT_NAME, 50,))


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = math.floor(count/60)
    count_sec = count % 60
    if count_sec == 0:
        count_sec = "00"
    elif count_sec < 11:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(count_txt, text=f"{count_min}:{count_sec}")
    if count > 0:

       global timer
       timer = window.after(1000, count_down, count-1)
    else:
        start_timer()
        marks = ""
        work_session = math.floor(reps/2)
        for _ in range(work_session):
            marks += '✔️'
        check_mark.config(text=marks)
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.config(padx=100, pady=50, bg=YELLOW)
window.title("Pomodoro")

title = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME,50,))
title.grid(row = 0 ,column = 1)
canvas = Canvas(width=200,height=224, bg=YELLOW, highlightthickness=0)
tomato_png = PhotoImage(file='tomato.png')
canvas.create_image(100, 112, image=tomato_png)
count_txt = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(row=1, column=1)


start_btn = Button(text="start", bg=YELLOW, highlightthickness=0, command=start_timer)
Reset_btn = Button(text="reset", bg=YELLOW, highlightthickness=0, command = reset)
check_mark = Label(text="", bg=YELLOW, fg=GREEN)
check_mark.grid(row=3, column=1)
start_btn.grid(row=2, column=0)
Reset_btn.grid(row=2, column=2,)

window.mainloop()