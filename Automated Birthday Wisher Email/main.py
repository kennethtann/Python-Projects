# To run and test the code:
# 1. Set your details as environment variables (no passwords in the code):
#      export MY_EMAIL=you@example.com MY_PASSWORD=your-app-password SMTP_HOST=smtp.gmail.com
# 2. Use an app password from your email provider (Gmail: Google Account > Security > App passwords).
# 3. Update birthdays.csv to contain today's month and day.

import os
from datetime import datetime
import pandas
import random
import smtplib

my_email = os.environ.get("MY_EMAIL", "")
my_password = os.environ.get("MY_PASSWORD", "")
smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com")

today = datetime.now()
today_tuple = (today.month, today.day)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {(data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()}
if today_tuple in birthdays_dict:
    birthday_person = birthdays_dict[today_tuple]
    file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP(smtp_host) as connection:
        connection.starttls()
        connection.login(my_email, my_password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=birthday_person["email"],
            msg=f"Subject:Happy Birthday!\n\n{contents}"
        )
