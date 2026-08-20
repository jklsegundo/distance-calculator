import math

# Get the coordinates of the first point
x1 = float(input("Enter the first x value: "))
y1 = float(input("Enter the first y value: "))

# Get the coordinates of the second point
x2 = float(input("Enter the second x value: "))
y2 = float(input("Enter the second y value: "))

# Calculate the difference between the x and y coordinates
x_difference = x2 - x1
y_difference = y2 - y1

# Use the distance formula:
# distance = √((x2 - x1)² + (y2 - y1)²)
distance = math.sqrt(x_difference**2 + y_difference**2)

# Round the answer to 2 decimal places
distance = round(distance, 2)

# Display the result
print("The distance between the two points is:", distance)