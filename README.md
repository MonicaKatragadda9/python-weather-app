# Python Weather App

A simple desktop weather application built with **Python**, **Tkinter**, and the **OpenWeatherMap API**. Enter a city name to view its current temperature, weather description, feels-like temperature, humidity, and wind speed.

## Features

- Search for the current weather by city name
- Displays temperature in Celsius
- Shows weather description, feels-like temperature, humidity, and wind speed
- Handles empty city names, unknown cities, network errors, and API errors
- Simple graphical interface using Tkinter

## Requirements

- Python 3.9 or later
- Internet connection
- An OpenWeatherMap API key

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/python-weather-app.git
cd python-weather-app
```

### 2. Create and activate a virtual environment (recommended)

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

1. Create an account at [OpenWeatherMap](https://openweathermap.org/api).
2. Generate an API key from your account.
3. Copy `.env.example` and rename the copy to `.env`.
4. Replace `your_api_key_here` with your API key.

The `.env` file is ignored by Git, so your key will not be uploaded to GitHub. **Never paste your API key directly into `main.py` or commit your `.env` file.**

### 5. Run the application

```bash
python main.py
```

## Project structure

```text
python-weather-app/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Technologies used

- Python
- Tkinter
- Requests
- python-dotenv
- OpenWeatherMap Current Weather API

## How it works

1. The user enters a city name.
2. The application sends a request to the OpenWeatherMap current weather endpoint.
3. The API returns weather information in JSON format.
4. The application displays the selected weather details in the window.

## License

This project is available for learning and educational use.
