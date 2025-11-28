import tkinter
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"
from tkinter import *


class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        window = Tk()
        self.window = window
        self.window.title("Quizzler")
        self.score = 0

        self.window.config(bg=THEME_COLOR, padx=20, pady=20, height=700, width=350)

        # score board

        self.score_label = Label(text=f"Score: {self.score} ", fg="white", bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1)

        self.canvas = Canvas(self.window, width=300, height=250, bg="white")
        self.question_text = self.canvas.create_text(150, 125, text="Some Question", fill=THEME_COLOR, width=280,
                                                     font=('Helvetiva 15 bold'))
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        img1 = PhotoImage(file="images/true.png")
        img2 = PhotoImage(file="images/false.png")

        self.true_btn = Button(image=img1, highlightthickness=0, command=self.right)
        self.true_btn.grid(row=2, column=0)

        self.false_btn = Button(image=img2, highlightthickness=0, command=self.wrong)
        self.false_btn.grid(row=2, column=1)
        self.get_next_question()
        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score:{self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text,text=q_text)
        else:
            self.canvas.itemconfig(self.question_text,text = "You reached the end of the quiz !!")
            self.true_btn.config(state="disabled")
            self.false_btn.config(state="disabled")
    def right(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)
    def wrong(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)
    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)