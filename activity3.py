city = input("Enter your city name: ")
temp = float(input("Enter today's temperature in C: "))

if temp > 35:
    print("Scorching Hot")
elif temp > 25:
    print("Great day to go outside")
elif temp > 15:
    print("Breezy")
else:
    print("Grab a jacket before you go out")
