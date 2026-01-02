import requests
parameters={
    "amount":10,
    "type":"boolean"
}

def create_question():
    question_data = requests.get("https://opentdb.com/api.php", params=parameters).json()["results"]
    return question_data