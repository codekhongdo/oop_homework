import math
class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
class LineSegment:
    def __init__(self,*arg):
        if len(arg) == 2 :
            if isinstance (arg[0],Point) and isinstance (arg[1],Point):
                self.__d1 = arg[0]
                self.__d2 = arg[1]
        elif len(arg) == 0:
            self.__d1 = Point(8,0)
            self.__d2 = Point(1,0)
        elif len(arg) == 4:
            if isinstance (arg[0],int) and isinstance (arg[1],int) and isinstance (arg[2],int) and isinstance (arg[3],int):
                self.__d1 = Point(arg[0],arg[1])
                self.__d2 = Point(arg[2],arg[3])
        elif len(arg)==1:
            if isinstance (arg[0],LineSegment):
                self.__d1==arg[0].__d1
                self.__d2==arg[0].__d2   
    def length(self):
        return math.sqrt((self.__d2.x - self.__d1.x)**2 + (self.__d2.y - self.__d1.y)**2)    
list_line=[]
num = int(input("Nhap so doan thang: "))
def Max_line(num):
    for i in range(num):
        print(f"Nhap doan thang thu {i+1}: ")
        x1 = int(input("Nhap x1: "))
        y1 = int(input("Nhap y1: "))
        x2 = int(input("Nhap x2: "))
        y2 = int(input("Nhap y2: "))
        line = LineSegment(x1,y1,x2,y2)
        list_line.append(line)
    max_length = 0
    for line in list_line:
        if line.length() > max_length:
            max_length = line.length()
    print(f"Do dai doan thang dai nhat: {max_length}")
Max_line(num)