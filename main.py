# Enviormental Monitoring Station
# Raspberry Pi Zero 2 W
# Project 001
temperature = 72.6
morning= float(input("What is the current temperature this morning? "))
afternoon = float(input("What is the current temperature this afternoon? "))
night = float(input("What is the current temperature this evening? "))
humidity = 45
atmospheric_pressure = 1013
average = (morning + afternoon + night) / 3
print(f"Today's Forcast has a current temperature of {temperature} °F with a current humidity of {humidity} % a current atmospheric pressure of {atmospheric_pressure} hPa and an average temperature of {average:.2f} °F")
temperature_change = afternoon - morning
if temperature_change > 0:
  print (f"The temperature has increased {temperature_change:.2f} °F")
elif temperature_change < 0:
  print(f"The temperature has decreased {abs(temperature_change):.2f} °F")
else:
  print("The temperature has remained the same.")
  
        
