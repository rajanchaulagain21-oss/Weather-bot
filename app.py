'''User bata disctrit line
Weather data fetch garne
Print garne
Database save
Message send viber ma
'''


import mysql.connector
import requests
import json

city_request = input("Enter the name of your City: ").capitalize()
date = input("Enter today date (year-MM-DD): ")

connect = mysql.connector.connect(
    host="localhost",
    user="root",
    port=3306,
    database="nepal_weather_data"
)

terminal = connect.cursor()

terminal.execute("""
SELECT District, Date, Max_temp, Min_temp, Rainfall
FROM nepal_weather_data
WHERE District = %s and Date = %s
""", (city_request, date))

rows = terminal.fetchall()


if not rows:
    print(f"❌ Sorry! Weather data for '{city_request}' was not found.")
    print("🔍 Please check the city name and try again.")

else:
    for row in rows:
        print(
            f"""
📍 District : {row[0]}
📅 Date     : {row[1]}
🌡️ Max Temp : {row[2]}°C
🥶 Min Temp : {row[3]}°C
🌧️ Rainfall : {row[4]} mm
"""
        )

        if row[2] >= 30 and row[4] > 0:
            print("☀️🌧️ It may be hot and rainy today. Carry an umbrella ☔ and drink plenty of water 💧.")
        elif row[2] >= 30:
            print("☀️ It may be quite hot today. Stay hydrated 💧 and avoid excessive sun exposure 😎.")
        elif row[4] > 0:
            print("🌧️ Rain is expected today. Don't forget to carry an umbrella ☔.")
        else:
            print("🌤️ Weather looks pleasant today. Have a great day! 😊")

        print("━" * 80)

connect.close()

url = "https://chatapi.viber.com/pa/post"

auth_token = "56a1932885b2d9dc-6bb959f505570f91-ef71217418414dbc"
sender_id = "tvgda4xFe3/k8tY3TapsVg=="

if not rows:
    text = f"❌ Sorry! Weather data for '{city_request}' was not found."

else:
    text = ""

    for row in rows:
        text += f"""
🌦 Weather Report

📍 District : {row[0]}
📅 Date     : {row[1]}
🌡️ Max Temp : {row[2]}°C
🥶 Min Temp : {row[3]}°C
🌧️ Rainfall : {row[4]} mm
"""

        if row[2] >= 30 and row[4] > 0:
            text += "\n☀️🌧 Hot & rainy day. Carry umbrella ☔\n"
        elif row[2] >= 30:
            text += "\n☀️ Hot day. Stay hydrated 💧\n"
        elif row[4] > 0:
            text += "\n🌧 Rain expected. Take umbrella ☔\n"
        else:
            text += "\n🌤 Pleasant weather 😊\n"

        text += "━━━━━━━━━━━━━━━━━━━\n"

payload = {
    "auth_token": auth_token,
    "from": sender_id,
    "type": "text",
    "text": text
}

headers = {
    "Content-Type": "application/json"
}

r = requests.post(url=url, json=payload, headers=headers)

print(r.json())