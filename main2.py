import requests
from datetime import datetime
lat = 52.229675
lng = 21.012230
# respone = requests.get(url="http://api.open-notify.org/iss-now.json")
# data = respone.json()
# long = data["iss_position"]["longitude"]
# lat = data["iss_position"]["latitude"]
# print(long, lat)

parameteres = {
    "lat": lat,
    "lng": lng,
    "formatted": 0,
}

respone = requests.get(url="https://api.sunrise-sunset.org/json", params=parameteres)
respone.raise_for_status()
data = respone.json()
sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]
print(sunrise)
print(sunset)
time_now = datetime.now()