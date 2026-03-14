class NhanVien :
    def __init__(self,Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max):
        self.__Ho_ten = Ho_ten
        self.__Nam_sinh = Nam_sinh
        self.__gioi_tinh = gioi_tinh
        self.__dia_chi = dia_chi
        self.__he_so = he_so
        self.__luong_max = luong_max

class Congtacvien(NhanVien) :
    def __init__(self,Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max,thoi_gian,phu_cap):
        super().__init__(Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max)
        self.__thoi_gian=thoi_gian
        self.__phu_cap= phu_cap
class Nhanvienchinhthuc(NhanVien):
    def __init__(self,Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max,vi_tri):
        super().__init__(Ho_ten,Nam_sinh,gioi_tinh,dia_chi,he_so,luong_max)
        self.__vi_tri=vi_tri
class Truong_phong(NhanVien):
    def __init__(self, Ho_ten, Nam_sinh, gioi_tinh, dia_chi, he_so, luong_max,ngay,phu_cap):
        super().__init__(Ho_ten, Nam_sinh, gioi_tinh, dia_chi, he_so, luong_max)
        self.__ngay=ngay
        self.phu_cap=phu_cap
        