import smtplib
import random
import datetime as dt


now = dt.datetime.now()
weekday = now.weekday()

my_email = "demoncommander12@gmail.com"
password = "wkbj yixj aduj vrry"

client = "demoncommander1242@yahoo.com"

if weekday == 1:
    with open("quotes.txt") as file:
        list_of_quotes = file.read().split('\n')
        quote = random.choice(list_of_quotes)

    with smtplib.SMTP("smtp.gmail.com") as connection:
        # ttls stands for transfer layer and provide security
        connection.starttls()
        connection.login(my_email,password)
        connection.sendmail(from_addr=my_email, to_addrs=client, msg=f"Subject:Motivation!! \n\n {quote}")

else:
    print("today is not monday !! no motivation")

# Date time module

