import tkinter as tk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt


def load_data():
    try:
        url = "https://raw.githubusercontent.com/datasets/covid-19/main/data/countries-aggregated.csv"
        data = pd.read_csv(url)
        data["Date"] = pd.to_datetime(data["Date"])
        return data
    except:
        messagebox.showerror("Error", "Unable to load data. Check internet connection.")
        return None


covid_data = load_data()

def show_global_stats():
    global covid_data
    if covid_data is None:
        return

    global_data = covid_data.groupby("Date")[["Confirmed", "Recovered", "Deaths"]].sum()
    latest = global_data.tail(1)

    confirmed = int(latest["Confirmed"].iloc[0])
    recovered = int(latest["Recovered"].iloc[0])
    deaths = int(latest["Deaths"].iloc[0])

    messagebox.showinfo(
        "Global Statistics",
        f"🌍 Global COVID-19 Latest Stats:\n\n"
        f"✔ Confirmed: {confirmed}\n"
        f"✔ Recovered: {recovered}\n"
        f"✔ Deaths: {deaths}"
    )
def show_country_stats():
    country = country_entry.get().strip()
    if covid_data is None or country == "":
        messagebox.showwarning("Missing", "Enter a country name!")
        return

    df = covid_data[covid_data["Country"].str.lower() == country.lower()]

    if df.empty:
        messagebox.showerror("Error", "Country not found!")
        return

    latest = df.tail(1)

    confirmed = int(latest["Confirmed"].iloc[0])
    recovered = int(latest["Recovered"].iloc[0])
    deaths = int(latest["Deaths"].iloc[0])

    messagebox.showinfo(
        "Country Statistics",
        f"📍 {country.title()} Latest COVID-19 Stats:\n\n"
        f"✔ Confirmed: {confirmed}\n"
        f"✔ Recovered: {recovered}\n"
        f"✔ Deaths: {deaths}"
    )

def show_global_graph():
    global covid_data
    global_data = covid_data.groupby("Date")[["Confirmed", "Recovered", "Deaths"]].sum()

    plt.figure(figsize=(10, 5))
    plt.plot(global_data.index, global_data["Confirmed"], label="Confirmed")
    plt.plot(global_data.index, global_data["Recovered"], label="Recovered")
    plt.plot(global_data.index, global_data["Deaths"], label="Deaths")
    plt.title("Global COVID-19 Trend")
    plt.xlabel("Date")
    plt.ylabel("Count")
    plt.legend()
    plt.grid(True)
    plt.show()


window = tk.Tk()
window.title("COVID-19 Data Analysis")
window.geometry("400x400")
window.config(bg="#e8f0ff")

title = tk.Label(window, text="COVID-19 Analysis App",
                 font=("Arial", 18, "bold"), bg="#e8f0ff", fg="#003399")
title.pack(pady=15)

btn_global = tk.Button(window, text="🌍 Show Global Stats",
                       font=("Arial", 14), command=show_global_stats)
btn_global.pack(pady=10)

tk.Label(window, text="Enter Country Name:",
         font=("Arial", 12), bg="#e8f0ff").pack()
country_entry = tk.Entry(window, font=("Arial", 14))
country_entry.pack(pady=5)

btn_country = tk.Button(window, text="📍 Show Country Stats",
                        font=("Arial", 14), command=show_country_stats)
btn_country.pack(pady=10)

btn_graph = tk.Button(window, text="📊 Show Global Graph",
                      font=("Arial", 14), command=show_global_graph)
btn_graph.pack(pady=20)

window.mainloop()
