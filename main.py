from tkinter import *
from tkinter import filedialog, messagebox
from tkinter import ttk
import customtkinter as ctk
from steg.encode import hide_message
from steg.decode import reveal_message

# Configure appearance
ctk.set_appearance_mode("dark")   # "dark", "light", or "system"
ctk.set_default_color_theme("dark-blue")  # "blue", "green", "dark-blue"

# Main app window
app = ctk.CTk()
app.title("Steganography Tool")
app.geometry("700x500")


def choose_image():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.bmp")])
    entry_image.delete(0, END)
    entry_image.insert(0, file_path)

def encode_message():
    input_image = entry_image.get()
    message = text_box.get("1.0", END).strip()
    if not input_image or not message:
        messagebox.showwarning("Warning", "Please select an image and enter a message!")
        return
    output = hide_message(input_image, message, "assets/hidden.png")
    messagebox.showinfo("Success", f"Message hidden in {output}")

def decode_message():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.bmp")])
    if not file_path:
        return
    msg = reveal_message(file_path)
    messagebox.showinfo("Hidden Message", msg)





# ---- UI Layout ----
title_label = ctk.CTkLabel(app, text="🔒 Steganography Tool", font=("Arial", 24, "bold"))
title_label.pack(pady=20)

frame = ctk.CTkFrame(app)
frame.pack(pady=10, padx=20, fill="both", expand=True)

# Image input
ctk.CTkLabel(frame, text="Choose Image:", font=("Arial", 14)).pack(pady=5)
entry_image = ctk.CTkEntry(frame, width=400)
entry_image.pack(pady=5)
ctk.CTkButton(frame, text="Browse", command=choose_image).pack(pady=5)

# Secret message input
ctk.CTkLabel(frame, text="Enter Secret Message:", font=("Arial", 14)).pack(pady=10)
text_box = ctk.CTkTextbox(frame, width=500, height=100)
text_box.pack(pady=5)

# Action buttons
button_frame = ctk.CTkFrame(frame)
button_frame.pack(pady=20)

ctk.CTkButton(button_frame, text="Hide Message", command=encode_message).grid(row=0, column=0, padx=10)
ctk.CTkButton(button_frame, text="Reveal Message", command=decode_message).grid(row=0, column=1, padx=10)

# Run app
app.mainloop()
