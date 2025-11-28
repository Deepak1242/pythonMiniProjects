import requests
from datetime import timedelta,datetime

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

api_key = "OD9DM28ISS29MX1P"
website_link = "https://www.alphavantage.co/query"
parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": "TSLA",
    "outputsize": "compact",
    "apikey": api_key,
}


response = requests.get(website_link, params=parameters)
response.raise_for_status()


data = response.json()
print(data)
previous = (datetime.now() - timedelta(2)).date()
yesterday = (datetime.now() - timedelta(1)).date()
today_date = datetime.today()
print(previous)
print(yesterday)

prev_points = float(data["Time Series (Daily)"][f"{previous}"]["4. close"])
yesterday_points = float(data["Time Series (Daily)"][f"{yesterday}"]["4. close"])

print(prev_points - yesterday_points)
incremental = (prev_points - yesterday_points) * (5/100)

if incremental < 0:
    print("stock price goes -5% points down !! Sell !!")
else:
    print("stock price goes +5% points up !! Buy more !!")

news_api = "4be3881ff7354da3988522160ff072a1"
news_web = "https://newsapi.org/v2/everything"

news_param = {
    "q": "tesla",
    "from": yesterday,
    "sortBy": "publishedAt",
    "apiKey": news_api
}

news_response = requests.get(news_web, params=news_param)
news_result = news_response.json()

news_title = news_result["articles"][0]["title"]
news_description = news_result["articles"][0]["description"]


print(news_title)
print(news_description)

import smtplib

my_email = "demoncommander12@gmail.com"
target_email = "demoncommander1242@gmail.com"

connection = smtplib.SMTP("smtp.yahoo.in")
connection.starttls()
connection.sendmail(from_addr=my_email, to_addrs=target_email, msg=f"Subject = {news_title} \n\n {news_description}")
connection.close()

