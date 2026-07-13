import customtkinter as ctk
from tkinter import messagebox
import string
import secrets
import pyperclip
from datetime import datetime
import os
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Password Generator Pro | Siddharth")
app.geometry("900x700")
app.resizable(False, False)

# =========================
# TITLE
# =========================

title = ctk.CTkLabel(
    app,
    text="🔐 PASSWORD GENERATOR PRO",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)

subtitle = ctk.CTkLabel(
    app,
    text="Generate Secure Passwords Instantly",
    font=("Arial", 15)
)
subtitle.pack()

developer = ctk.CTkLabel(
    app,
    text="Developed by Siddharth",
    font=("Arial", 14)
)
developer.pack()

# =========================
# PASSWORD LENGTH
# =========================

length_label = ctk.CTkLabel(
    app,
    text="Password Length : 16",
    font=("Arial",18)
)
length_label.pack(pady=(30,5))

length_var = ctk.IntVar(value=16)

def slider_event(value):
    length_label.configure(text=f"Password Length : {int(value)}")

slider = ctk.CTkSlider(
    app,
    from_=4,
    to=50,
    variable=length_var,
    width=400,
    command=slider_event
)

slider.pack(pady=10)

# =========================
# OPTIONS FRAME
# =========================

option_frame = ctk.CTkFrame(app)
option_frame.pack(pady=20)

uppercase = ctk.BooleanVar(value=True)
lowercase = ctk.BooleanVar(value=True)
numbers = ctk.BooleanVar(value=True)
symbols = ctk.BooleanVar(value=True)

ctk.CTkCheckBox(
    option_frame,
    text="Uppercase (A-Z)",
    variable=uppercase
).pack(anchor="w", padx=20, pady=5)

ctk.CTkCheckBox(
    option_frame,
    text="Lowercase (a-z)",
    variable=lowercase
).pack(anchor="w", padx=20, pady=5)

ctk.CTkCheckBox(
    option_frame,
    text="Numbers (0-9)",
    variable=numbers
).pack(anchor="w", padx=20, pady=5)

ctk.CTkCheckBox(
    option_frame,
    text="Symbols (!@#$)",
    variable=symbols
).pack(anchor="w", padx=20, pady=5)

exclude_similar = ctk.BooleanVar(value=False)

ctk.CTkCheckBox(
    option_frame,
    text="Exclude Similar Characters (O,0,I,l,1)",
    variable=exclude_similar
).pack(anchor="w", padx=20, pady=5)

# =========================
# PASSWORD OUTPUT
# =========================

password_var = ctk.StringVar()

password_entry = ctk.CTkEntry(
    app,
    textvariable=password_var,
    width=500,
    height=45,
    font=("Consolas",18),
    justify="center"
)
password_entry.pack(pady=20)

strength_label = ctk.CTkLabel(
    app,
    text="Strength : ---",
    font=("Arial",18,"bold"),
    text_color="orange"
)
strength_label.pack(pady=10)


# =========================
# PASSWORD GENERATOR
# =========================

def generate_password():
    global generate_count
    generate_count += 1
    chars = ""

    if uppercase.get():
        chars += string.ascii_uppercase

    if lowercase.get():
        chars += string.ascii_lowercase

    if numbers.get():
        chars += string.digits

    if symbols.get():
        chars += string.punctuation
         
    if exclude_similar.get():
        for ch in "O0Il1":
            chars = chars.replace(ch, "")

    if chars == "":
        messagebox.showerror("Error","Please select at least one option.")
        return

    password = "".join(
        secrets.choice(chars)
        for _ in range(length_var.get())
    )

    password_var.set(password)
    count_label.configure(
    text=f"Passwords Generated : {generate_count}"
    )

    upper_count = sum(1 for c in password if c.isupper())
    lower_count = sum(1 for c in password if c.islower())
    digit_count = sum(1 for c in password if c.isdigit())
    symbol_count = len(password) - upper_count - lower_count - digit_count

    stats_label.configure(
    text=f"Upper: {upper_count} | Lower: {lower_count} | Digits: {digit_count} | Symbols: {symbol_count}"
    )
    char_count.configure(
    text=f"Characters : {len(password)}"
    )

    entropy = round(len(password) * 6.5, 2)
    entropy_label.configure(
        text=f"Entropy : {entropy} bits"
    )

    score = 0

    if length_var.get() >= 12:
        score += 1

    if uppercase.get() and lowercase.get():
        score += 1

    if numbers.get():
        score += 1

    if symbols.get():
        score += 1

    if score <= 1:
        strength_label.configure(
            text="🔴 Strength : Weak",
            text_color="red"
        )
    

    elif score <= 3:
        strength_label.configure(
            text="🟡 Strength : Medium",
            text_color="yellow"
        )

    else:
        strength_label.configure(
            text="🟢 Strength : Strong",
            text_color="lightgreen"
        )

    if score <= 1:
        progress.set(0.30)

    elif score <= 3:
        progress.set(0.65)

    else:
        progress.set(1.0)


    history.append(password)

    if len(history) > 5:
        history.pop(0)

    history_box.delete("1.0", "end")

    for item in history[::-1]:
        history_box.insert("end", item + "\n")
    
    
def copy_password():

    if password_var.get() == "":
        return

    pyperclip.copy(password_var.get())
    messagebox.showinfo(
        "Copied",
        "Password copied successfully!"
    )


def clear_password():
    progress.set(0)
    password_var.set("")
    strength_label.configure(
        text="Strength : ---",
        text_color="orange"
    )

def save_password():

    if password_var.get() == "":
        return

    with open("saved_passwords.txt","a") as f:
        f.write(password_var.get()+"\n")

    messagebox.showinfo(
        "Saved",
        "Password Saved Successfully!"
    )

save_btn = ctk.CTkButton(
    app,
    text="💾 Save Password",
    command=save_password,
    width=200
)

save_btn.pack(pady=10)

# =========================
# BUTTONS
# =========================

button_frame = ctk.CTkFrame(app, fg_color="transparent")
button_frame.pack(pady=20)

generate_btn = ctk.CTkButton(
    button_frame,
    text="Generate",
    width=150,
    height=40,
    command=generate_password
)
generate_btn.grid(row=0,column=0,padx=10)
generate_btn.bind("<Double-Button-1>", lambda e: generate_password())

copy_btn = ctk.CTkButton(
    button_frame,
    text="Copy",
    width=150,
    height=40,
    command=copy_password
)
copy_btn.grid(row=0,column=1,padx=10)

clear_btn = ctk.CTkButton(
    button_frame,
    text="Clear",
    width=150,
    height=40,
    fg_color="red",
    hover_color="#990000",
    command=clear_password
)
clear_btn.grid(row=0,column=2,padx=10)

save_btn = ctk.CTkButton(
    button_frame,
    text="💾 Save",
    width=150,
    height=40,
    command=save_password
)

save_btn.grid(row=0, column=3, padx=10)

theme_switch = ctk.CTkSwitch(
    app,
    text="🌙 Dark Mode",
    onvalue="dark",
    offvalue="light"
)

theme_switch.select()
theme_switch.pack(pady=10)
theme_switch.pack(pady=10)

# =========================
# SHOW / HIDE PASSWORD
# =========================

show_password = ctk.BooleanVar(value=False)

def toggle_password():
    if show_password.get():
        password_entry.configure(show="")
    else:
        password_entry.configure(show="*")

password_entry.configure(show="*")

show_box = ctk.CTkCheckBox(
    app,
    text="👁 Show Password",
    variable=show_password,
    command=toggle_password
)
show_box.pack(pady=5)

# =========================
# PASSWORD STRENGTH BAR
# =========================

progress = ctk.CTkProgressBar(app, width=400)
progress.pack(pady=15)
progress.set(0)

# =========================
# PASSWORD HISTORY
# =========================

history = []
generate_count = 0

history_label = ctk.CTkLabel(
    app,
    text="Recent Passwords",
    font=("Arial",18,"bold")
)
history_label.pack()

history_box = ctk.CTkTextbox(
    app,
    width=500,
    height=120
)
history_box.pack(pady=10)

entropy_label = ctk.CTkLabel(
    app,
    text="Entropy : 0 bits",
    font=("Arial",16,"bold")
)
entropy_label.pack(pady=5)
char_count = ctk.CTkLabel(
    app,
    text="Characters : 0",
    font=("Arial",16)
)

char_count.pack()
stats_label = ctk.CTkLabel(
    app,
    text="Upper: 0 | Lower: 0 | Digits: 0 | Symbols: 0",
    font=("Arial", 15)
)
stats_label.pack(pady=5)

count_label = ctk.CTkLabel(
    app,
    text="Passwords Generated : 0",
    font=("Arial", 15, "bold")
)
count_label.pack()

tips = [
    "💡 Use passwords longer than 12 characters.",
    "🔒 Never share your password.",
    "🛡 Enable Two-Factor Authentication.",
    "🚫 Don't reuse old passwords.",
    "🔑 Store passwords in a password manager."
]

tip_label = ctk.CTkLabel(
    app,
    text=random.choice(tips),
    wraplength=500,
    font=("Arial",15),
    text_color="cyan"
)

tip_label.pack(pady=15)


clock = ctk.CTkLabel(
    app,
    text="",
    font=("Arial",15)
)

clock.pack()
def change_theme():

    if theme_switch.get() == "dark":
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")

def update_clock():

    now = datetime.now().strftime("%d-%m-%Y   %I:%M:%S %p")

    clock.configure(text=now)

    app.after(1000, update_clock)

update_clock()
def shortcut_copy(event):
    if password_var.get():
        pyperclip.copy(password_var.get())
        messagebox.showinfo("Copied", "Password Copied!")

app.bind("<Control-c>", shortcut_copy)

generate_password()

app.mainloop()