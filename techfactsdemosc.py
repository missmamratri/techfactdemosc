import tkinter as tk
import random

# List of facts
facts = [
  "The first domain name ever registered was 'symbolics.com' on March 15, 1985.",
  "The entire source code of the Apollo 11 guidance computer was less than 64KB, which is smaller than a typical smartphone photo.",
  "IBM's Deep Blue supercomputer became the first computer to defeat a reigning world chess champion, Garry Kasparov, in 1997.",
  "The term 'Wi-Fi' doesn't stand for anything. It's a brand name coined by the Wi-Fi Alliance as a play on 'Hi-Fi'.",
  "The largest hard drive ever built, the Seagate Exos 20TB, can store around 5000 HD movies.",
  "A single Google search requires more computing power than the entire Apollo 11 moon landing mission.",
  "The '404' error code used for broken links on the internet is named after the room 404 at CERN, where the World Wide Web was born.",
  "The iPhone's voice-activated assistant, Siri, was named after a Norwegian woman's name meaning 'beautiful victory'.",
]

# Create the main application window
app = tk.Tk()
app.title(" Tech Facts")
app.geometry("400x300")  # Set window size
app.config(bg="#D7ECF7")  #  background


# Create and configure the widgets
def show_facts():
  fact = random.choice(facts)
  facts_label.config(text=fact)


def add_facts():
  new_facts = new_facts_entry.get()
  facts.append(new_facts)
  new_facts_entry.delete(0, tk.END)


facts_label = tk.Label(app,
                       text="",
                       wraplength=300,
                       font=("Helvetica", 14, "bold"),
                       bg="#e6e6e6")
facts_button = tk.Button(app,
                         text="Show Tech Facts",
                         command=show_facts,
                         font=("Arial", 12),
                         bg="#4caf50",
                         fg="white")

# New facts
new_facts_entry = tk.Entry(app, width=50, font=("Helvetica", 14))
add_facts_button = tk.Button(app,
                             text="Add New facts",
                             command=add_facts,
                             font=("Arial", 12),
                             bg="#008CBA",
                             fg="white")

# Place the widgets in the window
facts_label.pack(pady=20)
facts_button.pack(pady=10)
new_facts_entry.pack(pady=10)
add_facts_button.pack(pady=5)

# Run the main event loop
app.mainloop()
