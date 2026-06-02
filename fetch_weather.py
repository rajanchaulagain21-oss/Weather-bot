import requests
import time
import csv


districts = [
    {"name": "Achham", "lat": 29.1171, "lon": 81.2982},
    {"name": "Arghakhanchi", "lat": 27.9946, "lon": 83.1511},
    {"name": "Baglung", "lat": 28.2612, "lon": 83.4116},
    {"name": "Baitadi", "lat": 29.5518, "lon": 80.5369},
    {"name": "Bajhang", "lat": 29.7548, "lon": 81.2294},
    {"name": "Bajura", "lat": 29.5606, "lon": 81.5645},
    {"name": "Banke", "lat": 28.1633, "lon": 81.7144},
    {"name": "Bara", "lat": 27.1082, "lon": 85.0311},
    {"name": "Bardiya", "lat": 28.3377, "lon": 81.4244},
    {"name": "Bhaktapur", "lat": 27.6710, "lon": 85.4298},
    {"name": "Bhojpur", "lat": 27.1856, "lon": 87.0543},
    {"name": "Chitwan", "lat": 27.5251, "lon": 84.3411},
    {"name": "Dadeldhura", "lat": 29.2974, "lon": 80.5901},
    {"name": "Dailekh", "lat": 28.8402, "lon": 81.7144},
    {"name": "Dang", "lat": 27.9926, "lon": 82.4951},
    {"name": "Darchula", "lat": 29.8515, "lon": 80.6019},
    {"name": "Dhading", "lat": 27.9540, "lon": 84.9782},
    {"name": "Dhankuta", "lat": 26.9744, "lon": 87.3235},
    {"name": "Dhanusa", "lat": 26.8525, "lon": 85.9757},
    {"name": "Dolakha", "lat": 27.7511, "lon": 86.1953},
    {"name": "Dolpa", "lat": 29.1764, "lon": 83.1511},
    {"name": "Doti", "lat": 29.1558, "lon": 80.9796},
    {"name": "Gorkha", "lat": 28.2863, "lon": 84.7291},
    {"name": "Gulmi", "lat": 28.0673, "lon": 83.2505},
    {"name": "Humla", "lat": 30.0125, "lon": 81.8211},
    {"name": "Ilam", "lat": 26.9118, "lon": 87.9237},
    {"name": "Jajarkot", "lat": 28.8953, "lon": 82.1834},
    {"name": "Jhapa", "lat": 26.5414, "lon": 87.8926},
    {"name": "Jumla", "lat": 29.2748, "lon": 82.1834},
    {"name": "Kailali", "lat": 28.7512, "lon": 80.8252},
    {"name": "Kalikot", "lat": 29.1416, "lon": 81.7144},
    {"name": "Kanchanpur", "lat": 28.8872, "lon": 80.2921},
    {"name": "Kapilvastu", "lat": 27.5878, "lon": 82.9751},
    {"name": "Kaski", "lat": 28.3949, "lon": 83.9911},
    {"name": "Kathmandu", "lat": 27.7172, "lon": 85.3240},
    {"name": "Kavrepalanchok", "lat": 27.5256, "lon": 85.5606},
    {"name": "Khotang", "lat": 27.1856, "lon": 86.7876},
    {"name": "Lalitpur", "lat": 27.6588, "lon": 85.3247},
    {"name": "Lamjung", "lat": 28.2727, "lon": 84.4116},
    {"name": "Mahottari", "lat": 26.8525, "lon": 85.8016},
    {"name": "Makwanpur", "lat": 27.4278, "lon": 85.0311},
    {"name": "Manang", "lat": 28.6667, "lon": 84.2333},
    {"name": "Mugu", "lat": 29.6015, "lon": 82.3456},
    {"name": "Mustang", "lat": 28.9984, "lon": 83.8473},
    {"name": "Myagdi", "lat": 28.4862, "lon": 83.4116},
    {"name": "Nawalpur", "lat": 27.5843, "lon": 84.1481},
    {"name": "Parasi", "lat": 27.5271, "lon": 83.6705},
    {"name": "Nuwakot", "lat": 27.9146, "lon": 85.1667},
    {"name": "Okhaldhunga", "lat": 27.3111, "lon": 86.5056},
    {"name": "Palpa", "lat": 27.8687, "lon": 83.5498},
    {"name": "Panchthar", "lat": 27.1856, "lon": 87.8242},
    {"name": "Parbat", "lat": 28.2116, "lon": 83.6744},
    {"name": "Parsa", "lat": 27.1511, "lon": 84.8811},
    {"name": "Pyuthan", "lat": 28.1189, "lon": 82.8711},
    {"name": "Ramechhap", "lat": 27.4361, "lon": 86.0886},
    {"name": "Rasuwa", "lat": 28.1258, "lon": 85.3240},
    {"name": "Rautahat", "lat": 26.9634, "lon": 85.3240},
    {"name": "Rolpa", "lat": 28.3243, "lon": 82.6391},
    {"name": "Rukum East", "lat": 28.7214, "lon": 82.8711},
    {"name": "Rukum West", "lat": 28.6833, "lon": 82.4667},
    {"name": "Rupandehi", "lat": 27.5020, "lon": 83.4475},
    {"name": "Salyan", "lat": 28.3411, "lon": 82.1834},
    {"name": "Sankhuwasabha", "lat": 27.5841, "lon": 87.2798},
    {"name": "Saptari", "lat": 26.5414, "lon": 86.7356},
    {"name": "Sarlahi", "lat": 26.9634, "lon": 85.5606},
    {"name": "Sindhuli", "lat": 27.2343, "lon": 85.9556},
    {"name": "Sindhupalchok", "lat": 27.9540, "lon": 85.6801},
    {"name": "Siraha", "lat": 26.6922, "lon": 86.3266},
    {"name": "Solukhumbu", "lat": 27.7511, "lon": 86.7356},
    {"name": "Sunsari", "lat": 26.6521, "lon": 87.1511},
    {"name": "Surkhet", "lat": 28.5912, "lon": 81.6338},
    {"name": "Syangja", "lat": 28.0967, "lon": 83.8188},
    {"name": "Tanahun", "lat": 27.9540, "lon": 84.2921},
    {"name": "Taplejung", "lat": 27.5841, "lon": 87.7356},
    {"name": "Terhathum", "lat": 27.1511, "lon": 87.5256},
    {"name": "Udayapur", "lat": 26.9118, "lon": 86.6356}
]

all_weather_record = []

for dist in districts:
    url = f"https://api.open-meteo.com/v1/forecast?latitude={dist['lat']}&longitude={dist['lon']}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=Asia/Kathmandu"

    try:
        response = requests.get(url, timeout= 10)
        if response.status_code == 200:
            data = response.json()
            if "daily" in data:
                req_record = data["daily"]
                for i in range(len(req_record['time'])):
                    record = {
                        "District": dist['name'],
                        "Latitude": dist['lat'],
                        "Longitude": dist['lon'],
                        "Date": req_record['time'][i],
                        "Max_temp": req_record['temperature_2m_max'][i],
                        "Min_temp": req_record['temperature_2m_min'][i],
                        "Rainfall": req_record['precipitation_sum'][i]
                    }

                    all_weather_record.append(record)

            else:
                print(f"No data for {dist["name"]}")

        else:
            print(f"Failed for {dist['name']} - Status{response.status_code}")
          

    

    except Exception as e:
        print(f"Error for {dist['name']}: {e}")
    
    time.sleep(0.5)



with open("nepal_weather_data.csv", "w", newline="") as file:
    fieldnames = ['District', 'Latitude', 'Longitude', 'Date', 'Max_temp', 'Min_temp', 'Rainfall']

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()  

    writer.writerows(all_weather_record)