import tkinter as tk
import time

def update_time():
    # Fetch current time in 12-hour AM/PM format
    current_time = time.strftime("%I:%M:%S %p")
    # Update the label text
    clock_label.config(text=current_time)
    # Schedule the function to run again after 1000ms (1 second)
    clock_label.after(1000, update_time)

# Initialize the main application window
root = tk.Tk()
root.title("Digital Clock")
root.geometry("450x150")
root.configure(bg="black")

# Create and style the text label
clock_label = tk.Label(
    root, 
    font=("Helvetica", 48, "bold"), 
    bg="black", 
    fg="#00FF00"  # Neon green color
)

# Center the label inside the window
clock_label.pack(expand=True)

# Trigger the time update process
update_time()

# Run the application event loop
root.mainloop()
