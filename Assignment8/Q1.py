def rectangle_area(length, width):
    return length * width

l = int(input("Enter length of rectangle: "))
w = int(input("Enter width of rectangle: "))

area = rectangle_area(l, w)
print("Area of rectangle =", area)
