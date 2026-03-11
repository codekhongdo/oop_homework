# cau 1
import math
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, p1):
        return math.sqrt((self.x - p1.x) ** 2 + (self.y - p1.y) ** 2)
A=Point(3, 4)
x=int(input("Enter Bx: "))
y=int(input("Enter By: "))
B=Point(x, y)
C=Point(-1*x, -1*y)
O=Point(0, 0)
print("Distance from A to B: ", A.distance(B))
print("Distance from B to O: ", A.distance(O))
# cau 2,3
class SieuNhan:
    def __init__(self, ten, vu_khi, mau_sac):
        self.ten = ten
        self.vu_khi = vu_khi    
        self.mau_sac = mau_sac
Gao=SieuNhan("Gao", "kiem", "Do")
xanh=SieuNhan("Xanh", "sung", "Xanh")
E=True
dssieunhan=[]
while E:
    num=int(input("So sieu nhan muon tao "))
    for i in range(num):
        ten=input("Nhap ten sieu nhan: ")
        vukhi=input("Nhap vu khi: ")
        mausac=input("Nhap mau sac: ")
        sieu_nhan_moi = SieuNhan(ten, vukhi, mausac)
        dssieunhan.append(sieu_nhan_moi)
    for sn in dssieunhan:
        print("Ten: ", sn.ten)
        print("Vu khi: ", sn.vu_khi)
        print("Mau sac: ", sn.mau_sac)
    E=False
#cau 4
class Dog:
    def __init__(self, name, mau_sac,giong,camxuc):
        self.name = name
        self.mau_sac = mau_sac
        self.giong = giong
        self.camxuc = camxuc
    def sua(self):
        print("Gau gau")
    
class car:
    def __init__(self, hang, mau_sac, kich_thuoc, gia):
        self.hang = hang
        self.mau_sac = mau_sac
        self.kich_thuoc = kich_thuoc
        self.gia = gia
    def tang_toc(self):
        print("Tang toc")




class tai_khoan:
    def __init__(self, ten, so_tien,so_tai_khoan,ngan_hang):
        self.ten = ten
        self.so_tien = so_tien
        self.so_tai_khoan = so_tai_khoan
        self.ngan_hang = ngan_hang
        def rut(self):
            print("Rut tien")

