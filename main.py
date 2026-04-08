import requests
from datetime import datetime
import os
from dotenv import load_dotenv
import smtplib
import time
load_dotenv()
email = os.getenv("EMAIL")
password = os.getenv("PASSW")

# WARSAW
MY_LAT = 52.229675 # Your latitude
MY_LONG = 21.012230 # Your longitude


response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

#Your position is within +5 or -5 degrees of the ISS position.


parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now()

#If the ISS is close to my current position
def is_close():
    if abs(MY_LAT - iss_latitude) < 5 and abs(MY_LONG - iss_longitude) < 5:
        return True
    else:
        return False

# and it is currently dark
def is_dark():
    if time_now.hour > sunset:
        return True
    else:
        return False

# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.
while True:
    if is_close() and is_dark():
        connection = smtplib.SMTP("smtp.gmail.com", port=587)
        connection.starttls()
        connection.login(user=email, password=password)
        connection.sendmail(from_addr=email, to_addrs=email, msg="Subject:LOOK UP!!!\n\nLook up !!!")
        connection.close()
    time.sleep(3)
