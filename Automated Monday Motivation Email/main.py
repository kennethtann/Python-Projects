import os
import smtplib
import datetime as dt
import random

# Set these before running (no passwords in the code):
#   export MY_EMAIL=you@gmail.com MY_PASSWORD=your-app-password
my_email = os.environ.get("MY_EMAIL", "")
password = os.environ.get("MY_PASSWORD", "")

now = dt.datetime.now()
weekday = now.weekday()
if weekday == 0:
    with open("quotes.txt") as quote_file:
        all_quotes = quote_file.readlines()
        quote = random.choice(all_quotes)

    print(quote)
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(my_email, password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=my_email,
            msg=f"Subject:Monday Motivation\n\n{quote}"
        )

