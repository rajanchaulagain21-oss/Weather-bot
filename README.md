# 🌦 Nepal Weather Automation System (API + Viber Bot)

This project automatically fetches weather data for all districts of Nepal, stores it, and sends weather updates directly to a Viber channel.

---

## 🚀 Project Overview

This system has two main parts:

### 1. fetch_weather.py
- Fetches weather data using Open-Meteo API
- Collects data for multiple Nepal districts
- Stores data in CSV (or dataset)
- Sends automatic weather report to Viber channel

### 2. app.py
- Reads saved weather data
- Displays or processes weather information
- Can be extended into web dashboard or API

---

## ⚙️ Features

- 📍 77+ districts weather data support  
- 🌡 Max & Min temperature tracking  
- 🌧 Rainfall data collection  
- 📡 Real-time API integration  
- 💾 CSV dataset generation  
- 📲 Automatic Viber channel messaging  
- 🔁 Fully automated workflow  

---

## 🛠 Tech Stack

- Python 3
- Requests (API calls)
- CSV module
- Open-Meteo API
- Viber Chat API

---
## ⚙️ How It Works

### 1. Data Collection
- `fetch_weather.py` sends API requests to Open-Meteo
- Loops through all districts of Nepal
- Extracts temperature & rainfall data

### 2. Data Storage
- Collected data is saved into a CSV file
- Each row contains district-wise weather info

### 3. Automation
- Weather summary message is generated
- Data is formatted into readable text

### 4. Viber Messaging
- Automated message is sent to Viber channel using API

### 5. Data Usage
- `app.py` reads stored dataset for processing or display

---
