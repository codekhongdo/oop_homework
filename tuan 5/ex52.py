class NhanVien :
    def __init__(self,Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max):
        self.__Ho_ten = Ho_ten
        self.__Nam_sinh = Nam_sinh
        self.__gioi_tinh = gioi_tinh
        self.__dia_chi = dia_chi
        if he_so > 0:
             self.__he_so = he_so
        else:
            raise ValueError("he so phai lon hon 0")
        self.__luong_max = luong_max
class Congtacvien(NhanVien) :
    def __init__(self,Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max,thoi_gian,phu_cap):
        super().__init__(Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max)
        if (thoi_gian==3) or (thoi_gian==6) or (thoi_gian==12):
            self.__thoi_gian=thoi_gian
        else:
            raise ValueError ("chi 3,6,12")
        self.__phu_cap= phu_cap
class Nhanvienchinhthuc(NhanVien):
    def __init__(self,Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max,vi_tri):
        super().__init__(Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max)
        self.__vi_tri=vi_tri
class Truong_phong(NhanVien):
    def __init__(self, Ho_ten, Nam_sinh, gioi_tinh, dia_chi, he_so, luong_max,ngay,phu_cap):
        super().__init__(Ho_ten, Nam_sinh, gioi_tinh, dia_chi, he_so, luong_max)
        self.__ngay=ngay
        self.__phu_cap=phu_cap
A=Congtacvien("nam",2007,"nam","hanoi",1,20,3,40)