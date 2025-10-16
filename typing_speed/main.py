import tkinter as tk
from tkinter import messagebox
import time
import random


sample_texts = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing fast is not about speed, it's about rhythm and accuracy.",
    "Python makes it easy to build powerful GUI applications with Tkinter.",
    "Practice makes perfect, so keep typing until it feels natural.",
    "Focus on accuracy first, and speed will come automatically."
]

class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("800x500")
        self.root.config(bg="#121212")

        self.sample_text = random.choice(sample_texts)
        self.start_time = None
        self.test_started = False

        
        tk.Label(root, text="Typing Speed Test", fg="white", bg="#121212",
                 font=("Arial", 22, "bold")).pack(pady=15)

        text_frame = tk.Frame(root, bg="#1E1E1E", bd=2, relief="groove")
        text_frame.pack(pady=20, padx=20, fill="x")

        self.sample_label = tk.Label(
            text_frame,
            text=self.sample_text,
            wraplength=750,
            fg="#00FFAA",           
            bg="#1E1E1E",
            font=("Arial", 14, "italic"),
            justify="center",
            anchor="center"
        )
        self.sample_label.pack(padx=10, pady=10)

        
        self.text_entry = tk.Text(root, height=6, width=80, wrap="word",
                                  font=("Consolas", 13),
                                  fg="white", bg="#2C2C2C",
                                  insertbackground="white")
        self.text_entry.pack(pady=10)
        self.text_entry.bind("<KeyPress>", self.start_timer)

        
        btn_frame = tk.Frame(root, bg="#121212")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Submit", command=self.calculate_speed,
                  bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=10).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Reset", command=self.reset_test,
                  bg="#FF5733", fg="white", font=("Arial", 12, "bold"), width=10).grid(row=0, column=1, padx=10)

        
        self.result_label = tk.Label(root, text="", fg="white", bg="#121212", font=("Arial", 14, "bold"))
        self.result_label.pack(pady=20)

    def start_timer(self, event):
        if not self.test_started:
            self.start_time = time.time()
            self.test_started = True

    def calculate_speed(self):
        if not self.test_started:
            messagebox.showinfo("Info", "Start typing to begin the test.")
            return

        end_time = time.time()
        total_time = (end_time - self.start_time) / 60  # minutes

        typed_text = self.text_entry.get("1.0", "end-1c").strip()
        word_count = len(typed_text.split())
        speed = word_count / total_time if total_time > 0 else 0

       
        correct_words = 0
        sample_words = self.sample_text.split()
        typed_words = typed_text.split()

        for i in range(min(len(sample_words), len(typed_words))):
            if sample_words[i] == typed_words[i]:
                correct_words += 1

        accuracy = (correct_words / len(sample_words)) * 100

        self.result_label.config(
            text=f"Speed: {speed:.2f} WPM | Accuracy: {accuracy:.2f}%"
        )

        if speed < 40:
            messagebox.showinfo("Result", "Keep practicing! Average speed is around 40 WPM.")
        elif speed < 70:
            messagebox.showinfo("Result", "Good job! You're above average.")
        else:
            messagebox.showinfo("Result", "Excellent! You're typing like a pro!")

    def reset_test(self):
        self.sample_text = random.choice(sample_texts)
        self.sample_label.config(text=self.sample_text)
        self.text_entry.delete("1.0", tk.END)
        self.result_label.config(text="")
        self.test_started = False
        self.start_time = None


if __name__ == "__main__":
    root = tk.Tk()
    app = TypingSpeedTest(root)
    root.mainloop()
