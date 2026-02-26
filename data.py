import requests

parameters = {
    "amount": 10,
    "type": "boolean",
    "category": 9,
}

response = requests.get(url="https://opentdb.com/api.php", params=parameters)
response.raise_for_status()
data = response.json()

print(data) 

if data["response_code"] != 0:
    print("API returned no questions.")
    question_data = []
else:
    question_data = data["results"]
