from tkinter import *
from quiz_brain import QuizBrain
import time
THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self,quiz:QuizBrain):
        self.quiz = quiz
        self.window =Tk()
        self.window.title("Quiz")
        self.window.configure(bg=THEME_COLOR,padx=20,pady=20)
        self.canvas = Canvas(self.window, width=300, height=250, bg="white")
        self.canvas.grid(row=1, column=0,columnspan=2,padx=20,pady=20)
        self.score_label = Label(self.window, text=f"Score:{self.quiz.score}",bg=THEME_COLOR,font=("Arial",20))
        self.score_label.grid(row=0,column=1)
        self.right_image=PhotoImage(file="./images/true.png")
        self.wrong_image = PhotoImage(file="./images/false.png")
        self.right_button=Button(self.window,image=self.right_image,command=self.true_button)
        self.wrong_button=Button(self.window,image=self.wrong_image,command=self.false_button)
        self.canvas_text=self.canvas.create_text(150,125,width=280,text="Text",font=("Arial",20,"italic"))
        self.right_button.grid(row=2,column=0)
        self.wrong_button.grid(row=2,column=1)
        self.next_question()

    def next_question(self):
        if self.quiz.still_has_questions():
            question_text = self.quiz.get_question()
            self.canvas.itemconfigure(self.canvas_text,text=f"Q.{self.quiz.question_number}.{question_text}")
        else:
            self.canvas.itemconfigure(self.canvas_text,text="No questions left")
            self.right_button.config(state="disabled")
            self.wrong_button.config(state="disabled")

    def main_loop(self):
        self.window.mainloop()

    def true_button(self):
        self.quiz.check_answer("True")
        self.next_question()
        self.increase_score()

    def false_button(self):
        self.quiz.check_answer("False")
        self.next_question()
        self.increase_score()

    def increase_score(self):
        self.score_label.config(text=f"Score:{self.quiz.score}")




