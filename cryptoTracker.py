import requests
import tkinter as tk
from datetime import datetime  # <-- to get current time

root = tk.Tk()
root.title("Crypto Price Tracker")
root.geometry("400x320")

label = tk.Label(root, text="Click below to get Bitcoin stats", font=("Helvetica", 12))
label.pack(pady=20)

def get_crypto_data():
    try:
        # Binance API (no key needed)
        url = "https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT"
        response = requests.get(url)
        data = response.json()
        
        # Extract fields
        price = data['lastPrice']
        price_change = data['priceChange']
        price_change_percent = data['priceChangePercent']
        high = data['highPrice']
        low = data['lowPrice']
        volume = data['volume']

        # Get current time
        now = datetime.now().strftime("%I:%M %p")  # Example: "02:35 PM"

        # Format all text
        text = (
            f"💰 Bitcoin (BTC/USDT)\n\n"
            f"Price: ${price}\n"
            f"24h Change: {price_change}  ({price_change_percent}%)\n"
            f"High: {high}\n"
            f"Low: {low}\n"
            f"Volume: {volume}\n\n"
            f"🕒 Last updated: {now}"
        )

        # Update label
        label.config(text=text, fg="darkblue")

         # 🔁 Auto-refresh every 30 seconds
        root.after(30000, get_crypto_data)

    except Exception as e:
        label.config(text=f"Something went wrong:\n{e}", fg="red")



button = tk.Button(root, text="Get BTC Data", command=get_crypto_data)
button.pack(pady=10)


root.mainloop()
