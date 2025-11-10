import tkinter as tk
from tkinter import scrolledtext
import ollama

# Function to get response from TinyLlama
def get_response():
    user_input = user_entry.get()
    if not user_input.strip():
        return
    
    # Show user message
    chat_box.config(state='normal')
    chat_box.insert(tk.END, f"You: {user_input}\n")
    chat_box.config(state='disabled')
    chat_box.see(tk.END)
    
    # Clear input
    user_entry.delete(0, tk.END)
    
    try:
        # Get bot response from TinyLlama
        response = ollama.chat(
            model='tinyllama',
            messages=[{"role": "user", "content": user_input}]
        )
        bot_reply = response['message']['content']
    except Exception as e:
        bot_reply = "Error: Could not connect to Ollama."
    
    # Show bot message
    chat_box.config(state='normal')
    chat_box.insert(tk.END, f"Bot: {bot_reply}\n\n")
    chat_box.config(state='disabled')
    chat_box.see(tk.END)

# Create main window
root = tk.Tk()
root.title("TinyLlama Chatbot")
root.geometry("700x500")  # Desktop size
root.resizable(False, False)

# Chat display area
chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', font=("Helvetica", 12))
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# User input field
user_entry = tk.Entry(root, font=("Helvetica", 12))
user_entry.pack(padx=10, pady=(0,10), fill=tk.X)
user_entry.focus()

# Send button
send_button = tk.Button(root, text="Send", command=get_response, font=("Helvetica", 12), bg="#0b93f6", fg="white")
send_button.pack(padx=10, pady=(0,10))

# Allow pressing Enter to send message
user_entry.bind("<Return>", lambda event: get_response())

# Run the Tkinter main loop
root.mainloop()
