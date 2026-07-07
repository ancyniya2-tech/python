#calculate the area of a triangle

base=20
height=14

area=0.5*base*height
print("Area of the triangle is:", area)

def triangle_area(base, height):
    area=0.5*base*height
    print(area)

triangle_area(15,10)

#calculate the area of a rectangle

length=30
width=20
area=length*width
print(area)

def rectangle_area(length, width):
    area=length*width
    return area

result = rectangle_area(20,10)
print(result)