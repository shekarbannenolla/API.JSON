import requests

print("*"*50)
print("Welcome to the Weather App!")
print("*"*50)


joke=input("enter 'joke' to get a random joke: ")
res=requests.get(url="https://official-joke-api.appspot.com/random_joke")
if res.status_code==200:
    data=res.json()
    print("Here's a joke for you:amazing")
    print(f"{data['setup']} - {data['punchline']}")
