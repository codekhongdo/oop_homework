class NhanVien:
    def __init__(self,tenNhanVien,luongCoban,heSoLuong,Luongmax):
        self.__tenNhanVien = tenNhanVien
        self.__luongCoban = luongCoban
        self.__heSoLuong = heSoLuong
        self.__Luongmax = Luongmax
    def __str__(self):
        return f"Ten nhan vien: {self.__tenNhanVien}, Luong co ban: {self.__luongCoban}, He so luong: {self.__heSoLuong}, Luong max: {self.__Luongmax}"
    def set_name(self,tenNhanVien):
        self.__tenNhanVien = tenNhanVien
    def get_name(self):
        return self.__tenNhanVien
    def set_luongCoban(self,luongCoban):
        self.__luongCoban = luongCoban
    def get_luongCoban(self):
        return self.__luongCoban
    def set_heSoLuong(self,heSoLuong):
        self.__heSoLuong = heSoLuong
    def get_heSoLuong(self):
        return self.__heSoLuong
    def set_Luongmax(self,Luongmax):
        self.__Luongmax = Luongmax
    def get_Luongmax(self):
        return self.__Luongmax
def tangluong(nhanvien):
    heosoluong_new=int(input("Nhap he so luong moi: "))
    nhanvien.set_heSoLuong(heosoluong_new)
    luongmoi = nhanvien.get_luongCoban() * nhanvien.get_heSoLuong()
    if luongmoi > nhanvien.get_Luongmax():
        print("Luong moi vuot qua muc luong max, khong the tang luong.")
    else:
        print(f"Luong moi sau khi tang: {luongmoi}")
def inThongtin(num):
    for i in range(num):
        tenNhanVien = input("Nhap ten nhan vien: ")
        luongCoban = float(input("Nhap luong co ban: "))
        heSoLuong = float(input("Nhap he so luong: "))
        Luongmax = float(input("Nhap luong max: "))
        nhanvien = NhanVien(tenNhanVien,luongCoban,heSoLuong,Luongmax)
        listNhanVien.append(nhanvien)
    for k in listNhanVien:
        print(k)
listNhanVien = []
num = int(input("Nhap so luong nhan vien: "))
inThongtin(num)
G=int(input("thay doi luong nhan vien thu may: "))
tangluong(listNhanVien[G-1])