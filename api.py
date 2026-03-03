import requests

print("*" * 40)
print("Welcome to the Weather App!")
print("*" * 40)

joke = input("enter 'joke' to get a random joke: ")

if joke.lower() == "joke":

    res = requests.get("https://official-joke-api.appspot.com/random_joke")

    if res.status_code == 200:
        data = res.json()

        print("Here's a joke for you:")
        print(f"{data['setup']} - {data['punchline']}")

    else:
        print("Failed to fetch joke")

else:
    print("Invalid input")