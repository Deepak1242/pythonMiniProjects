##################### Extra Hard Starting Project ######################
import datetime as dt
import pandas as pd
# 1. Update the birthdays.csv
import random
# 2. Check if today matches a birthday in the birthdays.csv
currdate = dt.datetime.now()
today_date = currdate.day
today_month = currdate.month

today_tuple = (today_month,today_date)

data = pd.read_csv("birthdays.csv")

birthday_dict = {(data_row["month"],data_row["day"]) : data_row for(index,data_row) in data.iterrows()}

rand_number = random.randint(1,3)

if today_tuple in birthday_dict:
    random_letter = f"letter_{rand_number}"
    with open(f"letter_templates/{random_letter}.txt") as letter:

        leter = letter.read()
        birthday_name = birthday_dict[today_tuple]["name"]
        new_letter = leter.replace("[NAME]",birthday_name)

        print(new_letter)

    import smtplib
    sender_email = "demoncommander12@gmail.com"
    password = "wkbj yixj aduj vrry"

    target_email = birthday_dict[today_tuple]["email"]

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(sender_email, password)
        connection.sendmail(from_addr=sender_email, to_addrs=target_email,msg=f"Subject:Happy Birthday {birthday_name}!!\n\n {new_letter}")










