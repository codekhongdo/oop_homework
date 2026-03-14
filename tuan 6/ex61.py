from math import gcd
class Phanso:
    def __init__(self,tu,mau):
        self.__tu=tu
        if (mau !=0):
            self.__mau=mau
        else:
            raise ValueError("mau so phai khac 0")
    def __add__(self,other):
        if self.__mau==other.__mau :
            return Phanso(self.__tu+other.__tu,self.__mau)
        else:
            return Phanso(self.__tu*other.__mau+other.__tu*self.__mau,self.__mau*other.__mau)
    def __sub__(self, other):
        if self.__mau==other.__mau :
            return Phanso(self.__tu-other.__tu,self.__mau)
        else:
            return Phanso(self.__tu*other.__mau-other.__tu*self.__mau,self.__mau*other.__mau)
    def __mul__(self, other):
        return Phanso(self.__tu*other.__tu,self.__mau*other.__mau)
    def __truediv__(self, other):
        return Phanso(self.__tu*other.__mau,self.__mau*other.__tu)
    def toi_gian(self):
        ucln=gcd(self.__tu,self.__mau)
        self.__tu //= ucln
        self.__mau //= ucln
        if self.__mau < 0:
            self.__tu *= -1
            self.__mau *= -1
    def is_toi_gian(self):
        return gcd(self.__tu,self.__mau)==1
    def __eq__(self,other):
        return self.__tu/self.__mau==other.__tu/other.__mau
    def __lt__(self, other):
        return self.__tu/self.__mau<other.__tu/other.__mau
    def __gt__(self, other):
        return self.__tu/self.__mau>other.__tu/other.__mau
    def __str__(self):
        if self.__mau==1 :
            return f"so nguyen {self.__tu}"
        else:
            return f"phan so {self.__tu}/{self.__mau}"
ds=[]
n=int(input("so phan so ban muon nhap : "))
for i in range(n):
    tu=int(input("nhap tu so: "))
    mau=int(input("nhap mau so:"))
    phanso=Phanso(tu,mau)
    phanso.toi_gian()
    ds.append(phanso)
for k in ds:
    print(k)
ds=sorted(ds)
for k in ds:
    print(k)
        
    