import os
import requests
from datetime import datetime, timezone
import smtplib
import time

# Settings come from environment variables, so no passwords live in the code:
#   export MY_EMAIL=you@example.com MY_PASSWORD=your-app-password SMTP_HOST=smtp.gmail.com
#   export MY_LAT=1.35 MY_LONG=103.82
MY_EMAIL = os.environ.get("MY_EMAIL", "")
MY_PASSWORD = os.environ.get("MY_PASSWORD", "")
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
MY_LAT = float(os.environ.get("MY_LAT", "1.3521"))     # default: Singapore
MY_LONG = float(os.environ.get("MY_LONG", "103.8198"))


def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    #Your position is within +5 or -5 degrees of the iss position.
    return MY_LAT-5 <= iss_latitude <= MY_LAT+5 and MY_LONG-5 <= iss_longitude <= MY_LONG+5


def is_night():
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

    # The API gives sunrise/sunset in UTC, so compare against the UTC hour too.
    time_now = datetime.now(timezone.utc).hour

    if sunrise < sunset:
        return time_now >= sunset or time_now <= sunrise
    return sunset <= time_now <= sunrise   # night spans midnight UTC


while True:
    time.sleep(60)
    if is_iss_overhead() and is_night():
        with smtplib.SMTP(SMTP_HOST) as connection:
            connection.starttls()
            connection.login(MY_EMAIL, MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=MY_EMAIL,
                msg="Subject:Look Up\n\nThe ISS is above you in the sky.".encode("utf-8")
            )


