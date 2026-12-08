
# Import tkinter for creating the GUI
import tkinter as tk
from tkinter import filedialog, messagebox

# -------------------- MAIN WINDOW --------------------

root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

# -------------------- TEXT EDITOR AREA --------------------

text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 12)
)

text.pack(expand=True, fill=tk.BOTH)

# -------------------- FILE FUNCTIONS --------------------

# Create a new file
def new_file():
    text.delete(1.0, tk.END)


# Open an existing file
def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = file.read()

            text.delete(1.0, tk.END)
            text.insert(tk.END, data)

        except Exception as error:
            messagebox.showerror("Error", str(error))


# Save the current file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(text.get(1.0, tk.END))

            messagebox.showinfo(
                "Info",
                "File saved successfully!"
            )

        except Exception as error:
            messagebox.showerror("Error", str(error))


# -------------------- MENU BAR --------------------

menu = tk.Menu(root)
root.config(menu=menu)

# Create File menu
file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)

file_menu.add_separator()

file_menu.add_command(label="Exit", command=root.quit)

# -------------------- RUN APPLICATION --------------------

root.mainloop()
