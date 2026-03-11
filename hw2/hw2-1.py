import math

def baseArea(radius):
    """Takes a single input radius - a number.
    Finds the area of a circle with the given radius.
    Returns the area."""
    area = math.pi * (radius **2)
    return area

def coneVolume(radius, height):
    """Takes two inputs - radius and height - both integers -
    that describe the dimensions of a 3-dimensional cone.
    Calculates the volume of the cone.  Returns this value."""
    volume = (1/3) * baseArea(radius) * height
    return round(volume, 2)

def cylinderVolume(radius, height):
    """Takes two inputs - radius and height - both integers -
    that describe the dimensions of a 3-dimensional cylinder.
    Calculates the volume of the cylinder.  Returns this value."""
    volume = baseArea(radius) * height
    return round(volume, 2)

# Define rocketVolume here

# Define doubleConeVolume here

# Define cylinderNoConeVolume here


# Test Calls
print("The volume of a cone with radius 7 and height 10 is", coneVolume(7, 18))
print("The value returned should be 923.63")
print()
print("The volume of a cylinder with radius 8 and height 15 is", cylinderVolume(8, 15))
print("The value returned should be 3015.93")
print()
print("The volume of a rocket with radius 4, cone height 14, and cylinder height 20 is", rocketVolume(4, 14, 20))
print("The value retunred should be 1239.88")
print()
print("The volume of a double cone with radius 5, cylinder height 10, and total height 30 is", doubleConeVolume(5, 10, 30))
print("The value returned should be 1309")
print()
print("The volume of a cylinder with a cone removed with radius 8 and height 30 is", cylinderNoConeVolume(8, 30))
print("The value returned should be 4021.24")
