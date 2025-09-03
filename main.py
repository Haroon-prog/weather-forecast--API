import requests

query=input("Enter the location to see the weather forecast:  ")
api_key="176f404cfc2a4606bac13222250309"
url=f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={query}"

r=requests.get(url)

data=r.json()

print(data)   #json data
print("\n**************************************\n")

print("Region:" ,data["location"]["name"])
print("Country:" ,data["location"]["country"])
print("weather condition:" ,data["current"]["condition"]["text"])



