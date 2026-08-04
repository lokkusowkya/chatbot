import tkinter as tk
from tkinter import scrolledtext
from chatbot import get_response
from datetime import datetime

# -----------------------------
# MAIN WINDOW
# -----------------------------
root = tk.Tk()
root.title("Smart FAQ Chatbot")
root.geometry("650x700")
root.configure(bg="#1E1E2E")
root.resizable(True, False)

# -----------------------------
# HEADER
# -----------------------------
header = tk.Frame(root, bg="#4C6EF5", height=60)
header.pack(fill="x")

title = tk.Label(
    header,
    text="🤖 Smart FAQ Chatbot",
    bg="#4C6EF5",
    fg="white",
    font=("Segoe UI", 18, "bold")
)
title.pack(pady=12)

# -----------------------------
# CHAT AREA
# -----------------------------
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="#2A2D3E",
    fg="white",
    padx=10,
    pady=10
)

chat_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

chat_area.tag_config("user", foreground="#00E5FF", font=("Segoe UI", 11, "bold"))
chat_area.tag_config("bot", foreground="#7CFC00", font=("Segoe UI", 11))
chat_area.tag_config("time", foreground="gray", font=("Segoe UI", 8))

chat_area.config(state=tk.DISABLED)

# -----------------------------
# FUNCTIONS
# -----------------------------
def add_message(sender, message, tag):

    current_time = datetime.now().strftime("%I:%M %p")

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, f"\n[{current_time}] ", "time")
    chat_area.insert(tk.END, f"{sender}: ", tag)
    chat_area.insert(tk.END, message + "\n")

    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)


def send_message(event=None):

    user_message = entry.get().strip()

    if user_message == "":
        return

    add_message("You", user_message, "user")

    entry.delete(0, tk.END)

    root.after(500, lambda: bot_reply(user_message))


def bot_reply(user_message):

    response = get_response(user_message)

    add_message("Bot", response, "bot")


def clear_chat():

    chat_area.config(state=tk.NORMAL)
    chat_area.delete("1.0", tk.END)
    chat_area.config(state=tk.DISABLED)

    welcome()


def welcome():

    add_message(
        "Bot",
        "Hello 👋\nI'm Smart FAQ Chatbot.\n\nAsk me about:\n"
        "• Python\n"
        "• Java\n"
        "• SQL\n"
        "• HTML\n"
        "• CSS\n"
        "• AI\n"
        "• OOP\n"
        "• Time\n"
        "• Date\n"
        "• Placements\n",
        "bot"
    )


# -----------------------------
# INPUT AREA
# -----------------------------
bottom = tk.Frame(root, bg="#1E1E2E")
bottom.pack(fill="x", pady=10)

entry = tk.Entry(
    bottom,
    font=("Segoe UI", 12),
    width=42
)

entry.pack(side=tk.LEFT, padx=10, ipady=7)

entry.bind("<Return>", send_message)

send_btn = tk.Button(
    bottom,
    text="Send",
    command=send_message,
    bg="#4C6EF5",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=10
)

send_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(
    bottom,
    text="Clear",
    command=clear_chat,
    bg="#FF6B6B",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=10
)

clear_btn.pack(side=tk.LEFT)

# -----------------------------
# WELCOME MESSAGE
# -----------------------------
welcome()

# -----------------------------
# START
# -----------------------------
root.mainloop()