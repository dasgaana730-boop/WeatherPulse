# WeatherPulse 🌦️

## About the Project

WeatherPulse is a simple Python project that I developed as part of the SOSC Recruitment Challenge 2. It fetches current weather information for Mangaluru, Karnataka, using the Open-Meteo API and displays the results in the terminal.

The main purpose of this project is to understand how APIs work and how Python can retrieve information from an external source.

## Information Displayed

The application currently displays:

- Temperature
- Relative humidity
- Feels-like temperature
- Wind speed
- Date and time of the weather reading

## Technologies Used

- Python
- Requests library
- Open-Meteo API

## API Details

**API Name:** Open-Meteo

**API Endpoint:**
https://api.open-meteo.com/v1/forecast

The API provides weather information without requiring an API key.

## Project Structure

```text
WeatherPulse/
│
├── .gitignore
├── main.py
└── README.md
```

## Getting Started

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Install the required library

Open the terminal and run:

```bash
python -m pip install requests
```

### 3. Run the project

Navigate to the project folder and execute:

```bash
python main.py
```

The current weather information for Mangaluru will be displayed in the terminal.

## How It Works

The program sends a GET request to the Open-Meteo API using the Requests library. The API returns weather information in JSON format. Python then extracts the required values and displays them in the terminal.

Basic error handling is also included to handle network issues and unexpected API responses.

## Note

This project was developed for learning and understanding basic API integration using Python.