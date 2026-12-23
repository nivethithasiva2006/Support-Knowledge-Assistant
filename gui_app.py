
import csv
import tkinter as tk
from tkinter import ttk, messagebox

# Load the knowledge base
try:
    with open("knowledge_base.csv", "r", encoding="utf-8-sig", newline="") as file:
        knowledge_base = list(csv.DictReader(file))
except FileNotFoundError:
    messagebox.showerror("Error", "knowledge_base.csv was not found.")
    raise SystemExit

# Main application window
root = tk.Tk()
root.title("NovaDesk Support Assistant")
root.geometry("750x600")
root.minsize(550, 450)
root.configure(bg="#f3f6fb")

# Header
header = tk.Frame(root, bg="#173b67", height=85)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="NovaDesk Support",
    font=("Segoe UI", 20, "bold"),
    fg="white",
    bg="#173b67"
).pack(pady=(14, 0))

tk.Label(
    header,
    text="Your virtual customer support assistant",
    font=("Segoe UI", 10),
    fg="#dce8f7",
    bg="#173b67"
).pack()

# Chat area
chat_frame = tk.Frame(root, bg="#f3f6fb")
scrollbar = ttk.Scrollbar(chat_frame)
scrollbar.pack(side="right", fill="y")

chat_area = tk.Text(
    chat_frame,
    wrap="word",
    font=("Segoe UI", 11),
    bg="white",
    fg="#263445",
    padx=15,
    pady=15,
    relief="flat",
    yscrollcommand=scrollbar.set,
    state="disabled"
)
chat_area.pack(fill="both", expand=True)

scrollbar.config(command=chat_area.yview)

chat_area.tag_config("user", foreground="#1459a6",
                     font=("Segoe UI", 11, "bold"))
chat_area.tag_config("assistant", foreground="#173b67",
                     font=("Segoe UI", 11, "bold"))
chat_area.tag_config("answer", foreground="#263445")

def add_message(sender, message, tag):
    chat_area.config(state="normal")
    chat_area.insert("end", sender + "\n", tag)
    chat_area.insert("end", message + "\n\n", "answer")
    chat_area.config(state="disabled")
    chat_area.see("end")


def find_answer(question):
    question = question.lower().strip()

    for article in knowledge_base:
        keywords = article.get("keywords", "").split("|")

        for keyword in keywords:
            if keyword.strip().lower() in question:
                return (
                    article.get("intent", "Unknown"),
                    article.get("kb_id", "Unknown"),
                    article.get("answer", "No answer available.")
                )

    return None


def send_message(event=None):
    question = question_entry.get().strip()

    if not question:
        return

    add_message("You:", question, "user")
    question_entry.delete(0, "end")

    result = find_answer(question)

    if result:
        intent, kb_id, answer = result

        response = (
            f"Category: {intent}\n"
            f"Knowledge Base ID: {kb_id}\n\n"
            f"{answer}"
        )
    else:
        response = (
            "Sorry, I could not identify your issue.\n"
            "Please contact the human support team for assistance."
        )

    add_message("NovaDesk Assistant:", response, "assistant")


# Input area
input_frame = tk.Frame(root, bg="#f3f6fb")
input_frame.pack(side="bottom", fill="x", padx=20, pady=10)
chat_frame.pack(fill="both", expand=True, padx=20, pady=(15, 5))
question_entry = ttk.Entry(
    input_frame,
    font=("Segoe UI", 12)
)
question_entry.pack(side="left", fill="x", expand=True, ipady=9)
question_entry.bind("<Return>", send_message)

send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    font=("Segoe UI", 11, "bold"),
    bg="#1769aa",
    fg="white",
    activebackground="#12558b",
    activeforeground="white",
    relief="flat",
    padx=22,
    pady=9,
    cursor="hand2"
)
send_button.pack(side="left", padx=(10, 0))

# Welcome message
add_message(
    "NovaDesk Assistant:",
    "Hello! Welcome to NovaDesk.\n"
    "How can I help you today?\n\n"
    "You can ask about login, password reset, billing, "
    "refunds, subscriptions or technical issues.",
    "assistant"
)

question_entry.focus()

root.mainloop()
