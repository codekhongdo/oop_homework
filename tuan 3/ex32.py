class Circle:
    def __init__(self,x,y, radius):
        self.x = x
        self.y = y
        self.radius = radius
class  point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
def inside(circle, point):
    distance = ((circle.x - point.x) ** 2 + (circle.y - point.y) ** 2) ** 0.5
    return distance <= circle.radius
class rectangle:
    def __init__(self,A, width, height):
        self.A = point(A.x, A.y)
        self.width = width
        self.height = height
def rectangle_inside(circle, rectangle):
    corners = [
        rectangle.A,
        point(rectangle.A.x + rectangle.width, rectangle.A.y),
        point(rectangle.A.x, rectangle.A.y + rectangle.height),
        point(rectangle.A.x + rectangle.width, rectangle.A.y + rectangle.height)
    ]
    return all(inside(circle, corner) for corner in corners)
def rectangle_circle_overlap(circle, rectangle):
    corners = [
        rectangle.A,
        point(rectangle.A.x + rectangle.width, rectangle.A.y),
        point(rectangle.A.x, rectangle.A.y + rectangle.height),
        point(rectangle.A.x + rectangle.width, rectangle.A.y + rectangle.height)
    ]
    return any(inside(circle, corner) for corner in corners)
    
O=Circle(150,100, 75)
x=int(input("Enter x: "))
y=int(input("Enter y: "))
P=point(x,y)
a=int(input("Enter x: "))
b=int(input("Enter y: "))
c=int(input("Enter width: "))
d=int(input("Enter height: "))
A=point(a,b)
R=rectangle(A,c,d)
print(inside(O, P))
print(rectangle_inside(O, R))
print(rectangle_circle_overlap(O, R))

 