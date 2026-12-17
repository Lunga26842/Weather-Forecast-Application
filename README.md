# Weather Forecast App

## Overview

The Weather Forecast App is a Python-based application that retrieves real-time weather information for different cities using the OpenWeather API.

Users can enter a city name and view its current weather conditions. The application also allows users to search for multiple cities without restarting the program.

## Features

- Retrieve real-time weather information.
- Display temperature in Celsius.
- Display feels-like temperature.
- Show humidity and weather conditions.
- Display wind speed.
- Provide simple weather recommendations.
- Search for multiple cities in one session.
- Handle invalid city names.
- Handle internet connection errors and request timeouts.
- Secure API key management using environment variables.

## Technologies Used

- Python
- OpenWeather API
- Requests
- JSON
- python-dotenv

## Requirements

- Python 3.13 or later
- An OpenWeather API key
- Internet connection

## Installation and Setup

1. Clone this repository:

   `git clone https://github.com/Lunga26842/Weather-Forecast-Application.git

2. Navigate into the project folder:
   `cd weather_app`

3. Install the required libraries:

   `pip install requests python-dotenv`

4. Create a `.env` file in the project folder and add your API key:

   `API_KEY=your_api_key`

5. Run the application:

   `python weather.py`

## API Configuration

This application uses the OpenWeather Current Weather API to retrieve weather information.

Get an API key from [OpenWeather](https://openweathermap.org/api).

**Security:** The API key is stored in an environment file and should never be uploaded to GitHub.

## What I Learned

Through this project, I practised:

- Working with external APIs.
- Sending HTTP requests using Python.
- Processing JSON responses.
- Working with Python dictionaries and nested data.
- Using loops and conditional statements.
- Handling exceptions with try and except.
- Managing environment variables.
- Protecting sensitive information using `.gitignore`.

## Future Improvements

- Add a graphical user interface.
- Display a five-day weather forecast.
- Improve the weather recommendation system.

---

**Author:** Lunga

**Project:** Weather Forecast App
