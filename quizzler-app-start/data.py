import requests

url = "https://opentdb.com/api.php?amount=10&type=boolean"

parameters = {
    "amount": 10,
    "type": "boolean"

}
response = requests.get(url,params=parameters)
response.raise_for_status()
response_json = response.json()

question_data = response_json["results"]

print(question_data)



