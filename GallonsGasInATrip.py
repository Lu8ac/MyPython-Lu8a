# name: Luz Ochoa
# program: Travel


#Initialize 
#1part
mpg = float(0.0)
destination = str ("")
miles = int (0)
gallonsNeeded = float (0.0) 
STARTING_POINT = str ("Houston") 
#in highCaps because is a kte

#3part
#Input
print (f"This program calculates the gallons of gas needed for a trip.")
print (f"Enter the miles to your destination and the number of miles your car can travel per gallon of gas.")
destination = str (input("Enter the destination: "))
miles = int (input("Enter the distance to the place in miles: "))
mpg = float (input("Enter my car Mpg: "))
 

#4part
#Process
gallonsNeeded = float (miles / mpg)

#5part
#Output
print (f"   ")
print (f"The trip from: {STARTING_POINT} to {destination}")
print (f"Will have a distance of: {miles} miles")
print (f"My car miles per gallon or MPG is = {mpg}")
print (f"Therefore the gallons I will Need to put in my vehicle are = {gallonsNeeded}")
print (f"   ")

    
#2part
#Data Test or TEST OUTPUT
print (f"Data Test")
print (f"Starting point allways is = {STARTING_POINT}")
print (f"destination = {destination}")
print (f"mpg = {mpg}")
print (f"miles = {miles}")
print (f"gallonsNeeded = {gallonsNeeded}")
