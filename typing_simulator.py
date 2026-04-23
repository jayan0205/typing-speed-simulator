
"""
Typing Speed Simulator
Simulates realistic typing speed based on configurable WPM (Words Per Minute)
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import time
import random
import os


class TypingSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Simulator")
        self.root.geometry("1000x700")
        
        self.is_typing = False
        self.typing_thread = None
        self.source_file_path = ""
        self.source_text = ""
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        # Control frame (minimal height)
        control_frame = ttk.Frame(self.root, padding=(6, 4))
        control_frame.grid(row=0, column=0, sticky="ew", padx=8, pady=(6, 2))
        control_frame.columnconfigure(1, weight=1)

        # File selection
        ttk.Button(control_frame, text="Select Text File", command=self.select_text_file).grid(row=0, column=0, padx=(0, 6), pady=0)
        self.file_var = tk.StringVar(value="No file selected")
        self.file_label = ttk.Label(control_frame, textvariable=self.file_var, anchor="w")
        self.file_label.grid(row=0, column=1, sticky="ew", padx=(0, 6), pady=0)
        
        # WPM Setting
        ttk.Label(control_frame, text="WPM:").grid(row=0, column=2, padx=(0, 4), pady=0)
        self.wpm_var = tk.StringVar(value="75")
        wpm_spinbox = ttk.Spinbox(
            control_frame,
            from_=1,
            to=300,
            textvariable=self.wpm_var,
            width=6
        )
        wpm_spinbox.grid(row=0, column=3, padx=(0, 6), pady=0)
        
        # Buttons
        self.start_button = ttk.Button(control_frame, text="Start", command=self.start_typing)
        self.start_button.grid(row=0, column=4, padx=(0, 4), pady=0)
        
        self.stop_button = ttk.Button(control_frame, text="Stop", command=self.stop_typing, state=tk.DISABLED)
        self.stop_button.grid(row=0, column=5, padx=(0, 4), pady=0)
        
        ttk.Button(control_frame, text="Clear", command=self.clear_text).grid(row=0, column=6, padx=0, pady=0)
        
        # Output area takes almost all available space
        output_frame = ttk.Frame(self.root)
        output_frame.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 2))
        output_frame.rowconfigure(0, weight=1)
        output_frame.columnconfigure(0, weight=1)
        self.output_text = scrolledtext.ScrolledText(output_frame, wrap=tk.WORD)
        self.output_text.grid(row=0, column=0, sticky="nsew")
        
        # Status Bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=2, column=0, sticky="ew", padx=8, pady=(0, 6))

    def select_text_file(self):
        """Select a source text file for typing simulation"""
        file_path = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read().strip()
        except UnicodeDecodeError:
            try:
                with open(file_path, "r", encoding="cp1252") as file:
                    text = file.read().strip()
            except OSError as error:
                messagebox.showerror("Error", f"Failed to read file:\n{error}")
                return
        except OSError as error:
            messagebox.showerror("Error", f"Failed to read file:\n{error}")
            return

        if not text:
            messagebox.showwarning("Warning", "The selected file is empty.")
            return

        self.source_file_path = file_path
        self.source_text = text
        self.file_var.set(f"Selected: {os.path.basename(file_path)}")
        self.status_var.set(f"Loaded {len(text)} characters")
    
    def start_typing(self):
        """Start the typing simulation"""
        if not self.source_text:
            messagebox.showwarning("Warning", "Please select a text file first.")
            return
        
        try:
            wpm = int(self.wpm_var.get())
            if wpm <= 0:
                messagebox.showerror("Error", "WPM must be greater than 0")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for WPM")
            return
        
        # Disable controls while typing
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.is_typing = True
        
        # Clear output
        self.output_text.delete("1.0", tk.END)
        
        # Start typing in separate thread
        self.typing_thread = threading.Thread(target=self.simulate_typing, args=(self.source_text, wpm))
        self.typing_thread.daemon = True
        self.typing_thread.start()
    
    def simulate_typing(self, text, wpm):
        """Simulate typing with realistic speed variation"""
        # Calculate average time per character
        # Average word = 5 characters + 1 space = 6 characters
        chars_per_minute = wpm * 6
        avg_time_per_char = 60 / chars_per_minute
        current_word_length = 0
        start_time = time.time()
        previous_char = ""
        
        for i, char in enumerate(text):
            if not self.is_typing:
                break

            elapsed_seconds = time.time() - start_time
            sleep_time = self.calculate_sleep_time(
                char,
                avg_time_per_char,
                current_word_length,
                previous_char,
                elapsed_seconds,
            )
            time.sleep(sleep_time)

            # Very low chance of typo + correction for alphanumeric keys
            typo_chance = 0.012
            if elapsed_seconds > 120:
                typo_chance = 0.018
            if char.isalnum() and random.random() < typo_chance:
                wrong_char = random.choice("abcdefghijklmnopqrstuvwxyz")
                if wrong_char.lower() == char.lower():
                    wrong_char = "x"
                self.root.after(0, self.append_char, wrong_char, i, len(text), False)
                time.sleep(avg_time_per_char * random.uniform(0.7, 1.2))
                self.root.after(0, self.delete_last_char)
                time.sleep(avg_time_per_char * random.uniform(0.8, 1.4))

            # Update output text in main thread
            self.root.after(0, self.append_char, char, i, len(text))

            if char.isalpha() or char in "'-":
                current_word_length += 1
            elif char.isspace() or char in ",.;:!?":
                current_word_length = 0

            previous_char = char

    def calculate_sleep_time(self, char, avg_time_per_char, current_word_length, previous_char, elapsed_seconds):
        """Calculate human-like delay based on character type and context"""
        sleep_time = avg_time_per_char * random.uniform(0.72, 1.28)

        # Inside a word, rhythm becomes slightly faster after first letters.
        if char.isalpha() and current_word_length >= 2:
            sleep_time *= random.uniform(0.88, 0.98)

        # Repeated letters are often typed with slightly faster finger repetition.
        if previous_char == char and char.isalpha():
            sleep_time *= random.uniform(0.82, 0.95)

        # Punctuation and sentence boundaries usually introduce a pause.
        if char in ",;:":
            sleep_time *= random.uniform(1.8, 2.8)
        elif char in ".!?":
            sleep_time *= random.uniform(2.8, 4.8)
        elif char == "\n":
            sleep_time *= random.uniform(2.2, 3.8)
            if previous_char == "\n":
                sleep_time *= random.uniform(1.4, 2.2)
        elif char in "()[]{}\"'":
            sleep_time *= random.uniform(1.2, 1.9)
        elif char in "@#$%^&*_=+\\|<>~`":
            sleep_time *= random.uniform(1.4, 2.4)

        # Digits and shift-required characters are usually slower to hit.
        if char.isdigit():
            sleep_time *= random.uniform(1.15, 1.8)
        if self.requires_shift(char):
            sleep_time *= random.uniform(1.2, 1.75)

        # Edge/far keys on QWERTY tend to have slightly slower movement.
        if char in "qQpPzZxX[]{}\\/":
            sleep_time *= random.uniform(1.08, 1.35)

        # Long words often create a tiny pause at the end.
        if char == " " and current_word_length >= 8:
            sleep_time *= random.uniform(1.3, 2.1)

        # Gradual fatigue over time: pace slows modestly in longer sessions.
        if elapsed_seconds > 45:
            fatigue_multiplier = 1 + min((elapsed_seconds - 45) / 320, 0.35)
            sleep_time *= fatigue_multiplier

        # Occasional thinking pause.
        if random.random() < 0.02:
            sleep_time *= random.uniform(1.8, 4.0)

        return sleep_time

    def requires_shift(self, char):
        """Return True when a character typically requires the Shift key"""
        shift_symbols = "~!@#$%^&*()_+{}|:\"<>?"
        return char.isupper() or char in shift_symbols
    
    def append_char(self, char, current_index, total_chars, update_progress=True):
        """Append character to output text"""
        if self.is_typing:
            self.output_text.insert(tk.END, char)
            self.output_text.see(tk.END)

            if update_progress:
                progress_percent = int((current_index + 1) / total_chars * 100)
                self.status_var.set(f"Typing... {progress_percent}% | {len(self.output_text.get('1.0', tk.END))-1} characters typed")

    def delete_last_char(self):
        """Delete the last character to simulate typo correction"""
        if self.is_typing and self.output_text.compare("end-1c", ">", "1.0"):
            self.output_text.delete("end-2c")
            self.output_text.see(tk.END)
    
    def stop_typing(self):
        """Stop the typing simulation"""
        self.is_typing = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.status_var.set("Stopped")
    
    def clear_text(self):
        """Clear output and selected source file"""
        if self.is_typing:
            self.stop_typing()
        self.output_text.delete("1.0", tk.END)
        self.source_file_path = ""
        self.source_text = ""
        self.file_var.set("No file selected")
        self.status_var.set("Ready")


def main():
    root = tk.Tk()
    app = TypingSimulator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
