from django.shortcuts import render
from django.conf import settings
from django.contrib import messages
import requests

# Create your views here.
def home(request):
    city=request.GET.get('city','kathmandu')
    API_KEY=settings.OPENWEATHER_API_KEY
    API_URL=f"{settings.OPENWEATHER_BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    response=requests.get(API_URL,timeout=5)
    if response.status_code==200:
       data=response.json()
       weather_data={
           'city':city,
           'temperature':data['main']['temp'],
           'humidity':data['main']['humidity'],
           'wind':data['wind']['speed'],
           'icon':data['weather'][0]['icon'],
           'description':data['weather'][0]['description']

       }
    else:
        weather_data={
            'city':city,
           'temperature':'N/A',
           'humidity':'cannot fetch data',
           'wind':'cannot fetch data',
           'icon':'cannot fetch data',
           'description':'cannot fetch data',
       }
        messages.error(request,"Unable to fetch data❗")
        
    

    return render(request,'weatherapp/home.html',{'weather':weather_data})