import tkinter as tk
import requests

def get_weather():
    city = city_entry.get()
    url = f"https://wttr.in/{city}?format=3"
    try:
        weather = requests.get(url).text
        result_label.config(text=weather)
    except:
        result_label.config(text="Error getting weather info")

root = tk.Tk()
root.title("Weather Info App")
root.geometry("300x200")

tk.Label(root, text="Enter city name:").pack(pady=5)
city_entry = tk.Entry(root)
city_entry.pack(pady=5)

tk.Button(root, text="Get Weather", command=get_weather).pack(pady=5)
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()