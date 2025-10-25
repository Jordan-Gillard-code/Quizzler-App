from tkinter import *
from quiz_brain import *

THEME_COLOR = "#375362"

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.feedback = True
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR, pady=20, padx=20)

        self.canvas = Canvas(width=300, height=250)
        self.question_text = self.canvas.create_text(150, 125,width= 280, text="example text", font=("Arial", 20, "italic"), fill=THEME_COLOR)
        self.canvas.grid(row=1,column=0,columnspan=2)

        self.label = Label(text=f"Score: 0", bg=THEME_COLOR, font=("Arial", 12), fg='white')
        self.label.grid(row=0, column=1, padx=20,pady=20)

        self.true_image = PhotoImage(file='images/true.png')
        self.true_button = Button(image=self.true_image, highlightthickness=0, command=self.true)
        self.true_button.grid(row=2,column=0, padx=20,pady=20)

        false_image = PhotoImage(file='images/false.png')
        self.false_button = Button(image=false_image, highlightthickness=0, command=self.false)
        self.false_button.grid(row=2, column=1, padx=20,pady=20)

        self.next_question()

        self.window.mainloop()

    def next_question(self):
        self.canvas.config(bg='white')
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text="You've reached the end of the quiz")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true(self):
        answer = "True"
        feedback = self.quiz.check_answer(answer)
        self.give_feedback(feedback)

    def false(self):
        answer = "False"
        feedback = self.quiz.check_answer(answer)
        self.give_feedback(feedback)

    def give_feedback(self, feedback):
        if feedback:
            self.canvas.config(bg='green')
            self.label.config(text=f"Score: {self.quiz.score}")
        else:
            self.canvas.config(bg='red')

        self.window.after(1000, self.next_question)

