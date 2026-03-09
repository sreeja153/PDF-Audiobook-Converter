import fitz
from gtts import gTTS
import tkinter as tk
from tkinter import filedialog, messagebox
from playsound import playsound

def select_pdf():
    file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    entry.delete(0, tk.END)
    entry.insert(0, file_path)

def convert_to_audio():
    pdf_path = entry.get()

    if pdf_path == "":
        messagebox.showerror("Error", "Please select a PDF file")
        return

    try:
        text = ""

        # Open PDF
        pdf = fitz.open(pdf_path)

        # Extract text
        for page in pdf:
            text += page.get_text()

        if text.strip() == "":
            messagebox.showerror("Error", "No text found in PDF")
            return

        # Convert text to speech
        tts = gTTS(text)

        audio_file = "audiobook.mp3"
        tts.save(audio_file)

        messagebox.showinfo("Success", "Audio file saved as audiobook.mp3")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def play_audio():
    try:
        playsound("audiobook.mp3")
    except:
        messagebox.showerror("Error", "Audio file not found")


# GUI
root = tk.Tk()
root.title("PDF to Audiobook Converter")
root.geometry("500x250")
root.configure(bg="#e6f2ff")

title = tk.Label(root, text="PDF to Audiobook Converter", font=("Arial", 16, "bold"), bg="#e6f2ff")
title.pack(pady=10)

frame = tk.Frame(root, bg="#e6f2ff")
frame.pack(pady=10)

entry = tk.Entry(frame, width=40)
entry.grid(row=0, column=0, padx=5)

browse = tk.Button(frame, text="Browse PDF", command=select_pdf)
browse.grid(row=0, column=1)

convert_btn = tk.Button(root, text="Convert to Audio", command=convert_to_audio, bg="green", fg="white", width=20)
convert_btn.pack(pady=10)

play_btn = tk.Button(root, text="Play Audio", command=play_audio, bg="blue", fg="white", width=20)
play_btn.pack(pady=5)

exit_btn = tk.Button(root, text="Exit", command=root.quit, bg="red", fg="white", width=20)
exit_btn.pack(pady=5)

root.mainloop()