# Question 1

def format_number(number, representation):
    return format(number, representation)
result = format_number(145, 'o')
print("Formatted Number:", result)

#Question 2

pi = 3.14
radius = 84
water_per_square_meter = 1.4
area = pi * (radius ** 2)
total_water = area * water_per_square_meter
print("Area of the Pond:", area, "square meters")
print("Total Water in the Pond:", int(total_water), "liters")

# Question 3

distance = 490          
time_minutes = 7        
time_seconds = time_minutes * 60
speed = distance / time_seconds
print("Distance:", distance, "meters")
print("Time:", time_seconds, "seconds")
print("Speed:", int(speed), "meters/second")