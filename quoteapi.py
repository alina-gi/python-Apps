import requests
import random
import tkinter as tk

root = tk.Tk()
root.title("Positive Quotes")
root.geometry("400x300")

# Initial label setup
label = tk.Label(
    root,
    text="Click the button to get a quote!",
    font=("Helvetica", 12, "italic"),
    wraplength=350,
    justify="center"
)
label.pack(pady=20)

# API endpoint
url = "https://api.api-ninjas.com/v1/quotes"
headers = {'X-Api-Key': 'vOP5IV1GUjbjKb3QFvHo8w==k8ZMTVetyRzALpdV'}  # your API key

# list of fun colors to randomly pick from
colors = ["#FFB6C1", "#98FB98", "#ADD8E6", "#FFD700", "#FFA07A", "#DDA0DD"]

def show_quote():
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            quote = data[0]['quote']
            author = data[0]['author'] if data[0]['author'] else "Unknown"

            # choose a random color each time
            bg_color = random.choice(colors)
            text_color = random.choice(["black", "white", "darkblue", "darkgreen"])

            # update the label’s text and colors dynamically
            label.config(
                text=f"\"{quote}\"\n\n— {author}",
                bg=bg_color,
                fg=text_color
            )

            # also change the window background color for fun
            root.config(bg=bg_color)

        else:
            label.config(text=f"Error: {response.status_code}")
    except Exception as e:
        label.config(text=f"Something went wrong:\n{e}")

# Button to trigger new quote
button_view = tk.Button(root, text="Show New Quote", command=show_quote)
button_view.pack(pady=10)

root.mainloop()
