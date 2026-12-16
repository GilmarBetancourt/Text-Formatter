import tkinter as tk
from tkinter import messagebox
import re

# Function to replace a character in a string
def replace_character_in_string():
    original_text = text_input.get("1.0", tk.END).strip()
    find_character = find_input.get()
    replace_character = replace_input.get()
    make_lowercase = lowercase_var.get()

    if not original_text or not find_character:
        messagebox.showwarning("Input Error", "Please enter the original text and the character to find.")
        return
    
    # Replace the find_character with replace_character
    new_text = original_text.replace(find_character, replace_character)

    # Use regex to replace consecutive occurrences of the replace_character with a single occurrence
    new_text = re.sub(rf'[{re.escape(replace_character)}]+', replace_character, new_text)

    if make_lowercase:
        new_text = new_text.lower()

    result_output.delete("1.0", tk.END)  # Clear previous output
    result_output.insert(tk.END, new_text)  # Display the new text

# Create the main window
root = tk.Tk(className="text-formatter")
root.title("Text Formatter")

# Create and place the widgets
tk.Label(root, text="Enter the text you want to format:").pack()
text_input = tk.Text(root, height=5, width=40)
text_input.pack()

tk.Label(root, text="Enter the character you want to find:").pack()
find_input = tk.Entry(root)
find_input.pack()

tk.Label(root, text="Enter the character you want to replace it with:").pack()
replace_input = tk.Entry(root)
replace_input.pack()

lowercase_var = tk.BooleanVar()
lowercase_check = tk.Checkbutton(root, text="Make lowercase", variable=lowercase_var)
lowercase_check.pack()

format_button = tk.Button(root, text="Format Text", command=replace_character_in_string)
format_button.pack()

tk.Label(root, text="Formatted text:").pack()
result_output = tk.Text(root, height=5, width=40)
result_output.pack()

# Start the GUI event loop
root.mainloop()
