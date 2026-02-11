import tkinter as tk
from tkinter import ttk
from datetime import datetime

class MinuteTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("180-Minute Timer")
        self.root.geometry("200x200")
        self.root.resizable(False, False)

        self.max_minutes = 180
        self.total_seconds = self.max_minutes * 60
        self.remaining_seconds = self.total_seconds
        self.running = False
        self.timer_id = None

        self.create_widgets()
        self.update_display()

    def create_widgets(self):
        # Compact timer display
        self.time_label = ttk.Label(
            self.root,
            text="",
            font=("Arial", 18),
            anchor="center"
        )
        self.time_label.pack(pady=5)

        # Small control buttons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=2)

        ttk.Button(button_frame, text="Start", width=6, command=self.start_timer).grid(row=0, column=0, padx=2)
        ttk.Button(button_frame, text="Pause", width=6, command=self.pause_timer).grid(row=0, column=1, padx=2)
        ttk.Button(button_frame, text="Reset", width=6, command=self.reset_timer).grid(row=0, column=2, padx=2)

        ttk.Button(self.root, text="Lap", width=8, command=self.record_lap).pack(pady=2)

        # Compact lap list
        self.lap_listbox = tk.Listbox(self.root, height=4, font=("Arial", 8))
        self.lap_listbox.pack(fill="both", expand=True, padx=5, pady=5)

    def update_display(self):
        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60
        self.time_label.config(text=f"{minutes:03}:{seconds:02}")

    def countdown(self):
        if self.running and self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            self.update_display()
            self.timer_id = self.root.after(1000, self.countdown)
        elif self.remaining_seconds == 0:
            self.running = False

    def start_timer(self):
        if not self.running and self.remaining_seconds > 0:
            self.running = True
            self.countdown()

    def pause_timer(self):
        if self.running:
            self.running = False
            if self.timer_id is not None:
                self.root.after_cancel(self.timer_id)

    def reset_timer(self):
        self.pause_timer()
        self.remaining_seconds = self.total_seconds
        self.update_display()
        self.lap_listbox.delete(0, tk.END)

    def record_lap(self):
        if self.running:
            minutes = self.remaining_seconds // 60
            seconds = self.remaining_seconds % 60
            lap_time = f"{minutes:03}:{seconds:02}"
            timestamp = datetime.now().strftime("%H:%M:%S")
            self.lap_listbox.insert(tk.END, f"{lap_time} | {timestamp}")


if __name__ == "__main__":
    root = tk.Tk()
    app = MinuteTimerApp(root)
    root.mainloop()