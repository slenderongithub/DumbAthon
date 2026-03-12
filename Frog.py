import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage
import random
from PIL import Image, ImageTk
import time

class FrogGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Frog Tongue Game")
        self.root.geometry("800x600")
        self.root.configure(bg="lightblue")

        self.canvas = tk.Canvas(root, width=800, height=500, bg="lightgreen")
        self.canvas.pack()

        # Load and resize frog image
        frog_img = Image.open("/Users/slender/Developer/Codes/Dumbathon/img/frog.png")
        frog_img = frog_img.resize((100, 100))  # Resize to a smaller size
        self.frog_image = ImageTk.PhotoImage(frog_img)

        # Create the frog image on the canvas
        self.frog = self.canvas.create_image(400, 475, image=self.frog_image)

        # Load insect image (assuming insect.png is your insect image)
        insect_img = Image.open("/Users/slender/Developer/Codes/Dumbathon/img/insect.png")
        insect_img = insect_img.resize((30, 30))  # Resize the insect image
        self.insect_image = ImageTk.PhotoImage(insect_img)

        # Game Labels
        self.timer_label = tk.Label(root, text="Time: 30", font=("Arial", 16), bg="lightblue")
        self.timer_label.pack(pady=10)

        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 16), bg="lightblue")
        self.score_label.pack(pady=10)

        self.score = 0
        self.time_left = 30
        self.insects = []  # This will store the insects as a list of (x, y, insect_id)
        self.spawn_speed = 2000
        
        self.leaderboard = []

        self.root.bind("<Button-1>", self.extend_tongue)

        self.update_timer()
        self.spawn_insect()

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.timer_label.config(text=f"Time: {self.time_left}")
            self.root.after(1000, self.update_timer)
        else:
            self.end_game()

    def extend_tongue(self, event):
        tongue = self.canvas.create_line(400, 450, event.x, event.y, fill="red", width=5)
        self.root.after(200, lambda: self.canvas.delete(tongue))

        hit_insect = None
        for insect in self.insects:
            insect_x, insect_y, insect_id = insect
            # Check if the mouse click is within the insect's bounds (here I assume each insect is 30x30)
            if insect_x - 15 < event.x < insect_x + 15 and insect_y - 15 < event.y < insect_y + 15:
                hit_insect = insect_id
                break

        if hit_insect:
            self.insects = [insect for insect in self.insects if insect[2] != hit_insect]  # Remove the hit insect
            self.canvas.delete(hit_insect)  # Delete the insect image
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.spawn_speed = max(500, self.spawn_speed - 100)

    def spawn_insect(self):
        if self.time_left > 0:
            x = random.randint(50, 750)
            y = random.randint(50, 400)

            # Create insect using the image and store its position
            insect_id = self.canvas.create_image(x, y, image=self.insect_image)
            self.insects.append((x, y, insect_id))  # Store the insect's position and id

            # Spawn the next insect after the specified speed delay
            self.root.after(self.spawn_speed, self.spawn_insect)

    def end_game(self):
        self.save_score()
        leaderboard_text = "\n".join([f"{i+1}. {score}" for i, score in enumerate(self.leaderboard[:5])])
        messagebox.showinfo("Game Over", f"Your score: {self.score}\n\nLeaderboard:\n{leaderboard_text}")
        self.root.quit()

    def save_score(self):
        self.leaderboard.append(self.score)
        self.leaderboard.sort(reverse=True)

if __name__ == "__main__":
    root = tk.Tk()
    game = FrogGame(root)
    root.mainloop()