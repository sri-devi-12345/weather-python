import  requests # we import this requests package  ... it is used to get a data when we sent the url

from dotenv import load_dotenv # we used dotenv to get a value from the env file

import os # we import a os here

from pprint import pprint # its helps to get a clear info

#we already import  the dotenv file so now we have to call that func

load_dotenv()

def get_current_weather():
    print("\n*** GET CURRENT WEATHER CONDITIONS ****\n ")
    
    city = input ("PLEASE  ENTER A CITY NAME :\n")
    
    requests_url = f'https://api.openweathermap.org/data/2.5/weather?&appid={os.getenv("API_key")}&q={city}&units=metric'
    #requests_url was written by me as a var name
    #https full link  was copied at the api call in api doc
    #in https link we dont have the lat and lon part ..cuz we havent gonna type that lat and lon here so we better avoid that 
    #instead of lat and lon ..we need to add "&q={city}&units=metric" q meant by query and the city is the input value which was typed by the user 
    #units= metric means the celsius to measure the temperature
    # all this requirements are already in the api doc
    #in appid ..we gonna have to call that API_KEY from the .env file thats y we typed as os.getenv (to get a env)
    
    
    
    
    print(requests_url)
    weather_data = requests.get(requests_url).json()
    #here we get a requests_url and convert this as json type
    
    #pprint(weather_data) # if we use this pprint here we got a info with understandable form
    
    
    #print(f"\n THE TEMP IS {weather_data["main"] ["temp"]:.1f}")
    
    print(f"\nCurrent weather for {weather_data['name']}")
    
    
    print(f"🌡️ Temperature: {weather_data['main']['temp']:.1f}°C")
    
    print(f"🤗 Feels Like: {weather_data['main']['feels_like']:.1f}°C")
    
    print(f"💧 Humidity: {weather_data['main']['humidity']}%")
    
    print(f"☁️ Weather: {weather_data['weather'][0]['description'].title()}")
    
    print(f"💨 Wind Speed: {weather_data['wind']['speed']} m/s")
        
get_current_weather()