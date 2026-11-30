import os
import tkinter as tk
from tkinter import messagebox
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather():
    city = city_entry.get().strip()

    if not city:
        result_label.config(text="Please enter a city name.", fg="#b42318")
        return

    if not API_KEY:
        messagebox.showerror(
            "API key missing",
            "Add your OpenWeatherMap API key to the .env file."
        )
        return

    search_button.config(state="disabled", text="Loading...")
    result_label.config(text="Fetching weather information...", fg="#344054")
    root.update_idletasks()

    try:
        response = requests.get(
            BASE_URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        if response.status_code == 404:
            result_label.config(text="City not found. Check the spelling.", fg="#b42318")
            return

        response.raise_for_status()
        data = response.json()

        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"].capitalize()
        wind_speed = data["wind"]["speed"]

        result_label.config(
            text=(
                f"{city_name}, {country}\n\n"
                f"{temperature:.1f} °C\n"
                f"{description}\n\n"
                f"Feels like: {feels_like:.1f} °C\n"
                f"Humidity: {humidity}%\n"
                f"Wind speed: {wind_speed} m/s"
            ),
            fg="#101828"
        )

    except requests.exceptions.Timeout:
        result_label.config(text="Request timed out. Please try again.", fg="#b42318")
    except requests.exceptions.ConnectionError:
        result_label.config(text="Network error. Check your internet connection.", fg="#b42318")
    
    except requests.exceptions.HTTPError:
        print("API Status Code:", response.status_code)
        print("API Error:", response.text)

        result_label.config(
            text="Weather service error. Check the VS Code terminal.",
            fg="#b42318"
        )

    except (KeyError, IndexError, ValueError):
        result_label.config(text="Unexpected response received from the weather service.", fg="#b42318")
    finally:
        search_button.config(state="normal", text="Get Weather")


root = tk.Tk()
root.title("Weather App")
root.geometry("430x520")
root.resizable(False, False)
root.configure(bg="#eef4ff")

title_label = tk.Label(
    root,
    text="Weather App",
    font=("Arial", 24, "bold"),
    bg="#eef4ff",
    fg="#174ea6"
)
title_label.pack(pady=(35, 8))

subtitle_label = tk.Label(
    root,
    text="Check the current weather in any city",
    font=("Arial", 11),
    bg="#eef4ff",
    fg="#475467"
)
subtitle_label.pack(pady=(0, 25))

city_entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=27,
    justify="center",
    relief="solid",
    bd=1
)
city_entry.pack(ipady=9, pady=5)
city_entry.insert(0, "Enter city name")

search_button = tk.Button(
    root,
    text="Get Weather",
    command=get_weather,
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#174ea6",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=22,
    pady=10
)
search_button.pack(pady=18)

result_label = tk.Label(
    root,
    text="Weather details will appear here.",
    font=("Arial", 12),
    bg="white",
    fg="#344054",
    justify="center",
    wraplength=350,
    width=35,
    height=12,
    relief="solid",
    bd=1
)
result_label.pack(padx=25, pady=10, fill="both")

footer_label = tk.Label(
    root,
    text="Powered by OpenWeatherMap",
    font=("Arial", 9),
    bg="#eef4ff",
    fg="#667085"
)
footer_label.pack(pady=10)

city_entry.bind("<Return>", lambda event: get_weather())

root.mainloop()
