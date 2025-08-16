import re
import math
from tkinter import *

# Function to calculate entropy
def calculate_entropy(password):
    charset_size = 0
    if re.search(r"[A-Z]", password):
        charset_size += 26
    if re.search(r"[a-z]", password):
        charset_size += 26
    if re.search(r"[0-9]", password):
        charset_size += 10
    if re.search(r"[^A-Za-z0-9]", password):
        charset_size += 32  # example for special chars

    if charset_size == 0:
        return 0
    entropy = len(password) * math.log2(charset_size)
    return round(entropy, 2)

# Function to check password strength
def check_password():
    password = password_entry.get()
    length_ok = len(password) >= 8
    has_upper = re.search(r"[A-Z]", password)
    has_lower = re.search(r"[a-z]", password)
    has_digit = re.search(r"[0-9]", password)
    has_special = re.search(r"[^A-Za-z0-9]", password)
    
    entropy = calculate_entropy(password)
    
    strength = "Weak"
    if entropy > 50 and length_ok and has_upper and has_lower and has_digit and has_special:
        strength = "Strong"
    elif entropy > 30:
        strength = "Moderate"
    
    result_label.config(text=f"Strength: {strength}\nEntropy: {entropy}")

# Tkinter GUI setup
root = Tk()
root.title("Password Strength Checker")

Label(root, text="Enter Password:").grid(row=0, column=0, padx=10, pady=10)
password_entry = Entry(root, show='*', width=30)
password_entry.grid(row=0, column=1, padx=10, pady=10)

check_button = Button(root, text="Check Strength", command=check_password)
check_button.grid(row=1, column=0, columnspan=2, pady=10)

result_label = Label(root, text="")
result_label.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()