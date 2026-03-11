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
    if (distance <= circle.radius*2):
        print("Diem nam trong hinh tron")
    else:
        print("Diem nam ngoai hinh tron")
O=Circle(150,100, 75)
x=int(input("Enter x: "))
y=int(input("Enter y: "))
P=point(x,y)
inside(O, P)

 