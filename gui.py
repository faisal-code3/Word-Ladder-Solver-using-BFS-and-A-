import tkinter as tk
from tkinter import messagebox, scrolledtext, font
from app import load_dictionary, compare_algorithms

root = tk.Tk()
root.title("Word Ladder Solver")
root.geometry("700x650")
root.configure(bg="#000000")

# Try to load icon, skip if not found
try:
    icon = tk.PhotoImage(file="icon.ico")
    root.iconphoto(True, icon)
except:
    pass

# Load dictionary once at startup
dictionary = load_dictionary("dictionary.txt")

# Custom fonts
title_font = font.Font(family="Segoe UI", size=20, weight="bold")
label_font = font.Font(family="Segoe UI", size=11)
button_font = font.Font(family="Segoe UI", size=11, weight="bold")

# Colors
bg_color = "#000000"
primary_color = "#1e90ff"
hover_color = "#4169e1"
text_color = "#ffffff"
entry_bg = "#1a1a1a"
result_bg = "#0a0a0a"

def on_button_hover(e):
    run_button.config(bg=hover_color)

def on_button_leave(e):
    run_button.config(bg=primary_color)

def run_word_ladder():
    start_word = start_entry.get().strip().lower()
    end_word = end_entry.get().strip().lower()

    if not start_word or not end_word:
        messagebox.showwarning("Input Error", "Please enter both start and end words.")
        return

    if len(start_word) != len(end_word):
        messagebox.showwarning("Input Error", "Start and end words must be the same length.")
        return

    # Clear the results box
    result_box.delete(1.0, tk.END)

    # Capture the print output of compare_algorithms
    import io
    import sys

    buffer = io.StringIO()
    sys.stdout = buffer
    compare_algorithms(start_word, end_word, dictionary)
    sys.stdout = sys.__stdout__

    result_box.insert(tk.END, buffer.getvalue())

# Main container frame
main_frame = tk.Frame(root, bg=bg_color)
main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)

# Title
title_label = tk.Label(main_frame, text="Word Ladder Solver", font=title_font, 
                       bg=bg_color, fg=text_color)
title_label.pack(pady=(0, 30))

# Input frame
input_frame = tk.Frame(main_frame, bg=bg_color)
input_frame.pack(pady=(0, 20))

# Start word
start_label = tk.Label(input_frame, text="Start Word", font=label_font, 
                       bg=bg_color, fg=text_color)
start_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))

start_entry = tk.Entry(input_frame, font=label_font, width=30, bg=entry_bg,fg=text_color, 
                      relief=tk.FLAT, bd=2, highlightthickness=1, 
                      highlightbackground="#ddd", highlightcolor=primary_color)
start_entry.grid(row=1, column=0, pady=(0, 15), ipady=8, ipadx=5)

# End word
end_label = tk.Label(input_frame, text="End Word", font=label_font, 
                    bg=bg_color, fg=text_color)
end_label.grid(row=2, column=0, sticky=tk.W, pady=(0, 5))

end_entry = tk.Entry(input_frame, font=label_font, width=30, bg=entry_bg, fg=text_color,
                    relief=tk.FLAT, bd=2, highlightthickness=1, 
                    highlightbackground="#ddd", highlightcolor=primary_color)
end_entry.grid(row=3, column=0, pady=(0, 20), ipady=8, ipadx=5)

# Run button
run_button = tk.Button(input_frame, text="Find Word Ladder", font=button_font, 
                      bg=primary_color, fg="white", activebackground=hover_color, 
                      activeforeground="white", relief=tk.FLAT, cursor="hand2",
                      command=run_word_ladder, bd=0, padx=40, pady=12)
run_button.grid(row=4, column=0, pady=(0, 10))

# Bind hover effects
run_button.bind("<Enter>", on_button_hover)
run_button.bind("<Leave>", on_button_leave)

# Results label
results_label = tk.Label(main_frame, text="Results", font=label_font, 
                        bg=bg_color, fg=text_color)
results_label.pack(anchor=tk.W, pady=(10, 5))

# Result box with custom styling
result_frame = tk.Frame(main_frame, bg=bg_color, highlightbackground="#ddd", 
                       highlightthickness=1)
result_frame.pack(fill=tk.BOTH, expand=True)

result_box = scrolledtext.ScrolledText(result_frame, font=("Consolas", 10),
                                      bg=result_bg, fg=text_color, 
                                      relief=tk.FLAT, padx=10, pady=10,
                                      wrap=tk.WORD)
result_box.pack(fill=tk.BOTH, expand=True)

# Bind Enter key to run
start_entry.bind('<Return>', lambda e: run_word_ladder())
end_entry.bind('<Return>', lambda e: run_word_ladder())

# Start the GUI loop
root.mainloop()