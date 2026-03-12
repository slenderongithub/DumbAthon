import tkinter as tk
from tkinter import messagebox
import random

def get_questions():
    return [
        {
            "question": "What is the capital of France?",
            "answers": ["Paris", "Rome", "Berlin", "Tokyo"],
            "correct": "Paris",
            "sarcasm": "Oh wow, geography genius! Paris is totally in Germany, right?"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "answers": ["Earth", "Mars", "Venus", "Jupiter"],
            "correct": "Mars",
            "sarcasm": "Mars is red, but you seem to be lost in space!"
        },
        {
            "question": "Who wrote 'To Kill a Mockingbird'?",
            "answers": ["Harper Lee", "Mark Twain", "J.K. Rowling", "Stephen King"],
            "correct": "Harper Lee",
            "sarcasm": "Mark Twain? Sure, let's just rewrite history while we're at it!"
        },
        {
            "question": "What is the largest mammal in the world?",
            "answers": ["Blue Whale", "Elephant", "Giraffe", "Great White Shark"],
            "correct": "Blue Whale",
            "sarcasm": "A shark as the largest mammal? Guess biology was optional for you."
        },
        {
            "question": "How many continents are there on Earth?",
            "answers": ["7", "6", "5", "8"],
            "correct": "7",
            "sarcasm": "8 continents? Did we discover a secret one no one told us about?"
        }
    ]

class TriviaGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sarcastic Trivia Game")
        self.root.configure(bg="black")

        self.questions = get_questions()
        random.shuffle(self.questions)
        self.current_question_index = 0
        self.score = 0

        self.title_label = tk.Label(root, text="Welcome to the Sarcastic Trivia Game!", font=("Arial", 20, "bold"), fg="#39ff14", bg="black")
        self.title_label.pack(pady=10)

        self.question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=600, justify="center", fg="#39ff14", bg="black")
        self.question_label.pack(pady=20)

        self.buttons_frame = tk.Frame(root, bg="black")
        self.buttons_frame.pack(pady=10)

        self.answer_buttons = []
        for _ in range(4):
            button = tk.Button(self.buttons_frame, text="", font=("Arial", 14), width=25, command=lambda b=_: self.handle_answer(b), fg="black", bg="#39ff14", activeforeground="#39ff14", activebackground="black", bd=2, relief="raised")
            button.pack(pady=5)
            self.answer_buttons.append(button)

        self.status_label = tk.Label(root, text="Score: 0", font=("Arial", 14), fg="#39ff14", bg="black")
        self.status_label.pack(pady=10)

        self.next_question()

    def next_question(self):
        if self.current_question_index < len(self.questions):
            question = self.questions[self.current_question_index]
            self.question_label.config(text=question["question"])
            for idx, answer in enumerate(question["answers"]):
                self.answer_buttons[idx].config(text=answer, state=tk.NORMAL, command=lambda b=idx: self.handle_answer(b))
        else:
            messagebox.showinfo("Game Over", f"Game over! Your final score: {self.score}")
            self.root.quit()

    def handle_answer(self, button_index):
        question = self.questions[self.current_question_index]
        selected_answer = question["answers"][button_index]

        if selected_answer == question["correct"]:
            self.score += 1
            self.status_label.config(text=f"Score: {self.score}")
            messagebox.showinfo("Correct!", "That's correct! Nicely done.")
        else:
            messagebox.showinfo("Wrong!", question["sarcasm"])

        self.current_question_index += 1
        self.next_question()

if __name__ == "__main__":
    root = tk.Tk()
    game = TriviaGame(root)
    root.mainloop()
