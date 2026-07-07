import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# List of supported languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Tamil": "ta",
    "Telugu": "te",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Korean": "ko"
}

# Function to translate text
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text to translate.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to copy translated text
def copy_text():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        messagebox.showinfo("Copied", "Translated text copied to clipboard!")

# GUI Window
root = tk.Tk()
root.title("Language Translator")
root.geometry("700x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🌍 Language Translator",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Input text
tk.Label(root, text="Enter Text:", font=("Arial", 12)).pack()

input_text = tk.Text(root, height=6, width=70)
input_text.pack(pady=5)

# Language selection frame
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="From").grid(row=0, column=0, padx=10)

source_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
source_lang.grid(row=0, column=1)
source_lang.set("English")

tk.Label(frame, text="To").grid(row=0, column=2, padx=10)

target_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
target_lang.grid(row=0, column=3)
target_lang.set("Hindi")

# Translate button
translate_btn = tk.Button(
    root,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
)
translate_btn.pack(pady=10)

# Output text
tk.Label(root, text="Translated Text:", font=("Arial", 12)).pack()

output_text = tk.Text(root, height=6, width=70)
output_text.pack(pady=5)

# Copy button
copy_btn = tk.Button(
    root,
    text="Copy",
    command=copy_text,
    bg="blue",
    fg="white",
    font=("Arial", 11, "bold")
)
copy_btn.pack(pady=10)

root.mainloop()