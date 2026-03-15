import json
class CanBo:
    def __init__(self,ten,tuoi,gioi_tinh,dia_chi):
        self.__ten=ten
        self.__tuoi=tuoi
        self.__gioi_tinh=gioi_tinh
        self.__dia_chi=dia_chi
    def __str__(self):
        return f"|name:{self.__ten}|tuoi:{self.__tuoi}|gioi tinh:{self.__gioi_tinh}|dia chi:{self.__dia_chi}"
    def ten_getter(self):
        return self.__ten
    def to_dict(self):
        return {
            "ho_ten": self.__ten,
            "tuoi": self.__tuoi,
            "gioi_tinh":self.__gioi_tinh,
            "dia_chi": self.__dia_chi,
            "loai":self.__class__.__name__,
        }
    @classmethod
    def from_dict(cls,d):
        return cls(d["ho_ten"],d["tuoi"],d["gioi_tinh"],d["dia_chi"])
class Congnhan(CanBo):
    def __init__(self, ten, tuoi, gioi_tinh, dia_chi,bac):
        super().__init__(ten, tuoi, gioi_tinh, dia_chi)     
        self.bac=bac
    @property
    def bac(self):
        return self.__bac
    @bac.setter
    def bac(self,bac):
         if not (0<=bac<=10):
            raise Bacerror(bac)
         self.__bac=bac
    def __str__(self):
        return f"{super().__str__()}|bac:{self.bac}|"
    def to_dict(self):
       d=super().to_dict()
       d["bac"]=self.bac
       return d
    @classmethod
    def from_dict(cls, d):
        return cls(d["ho_ten"],d["tuoi"],d["gioi_tinh"],d["dia_chi"],d["bac"])
class Kysu(CanBo):
    def __init__(self, ten, tuoi, gioi_tinh, dia_chi,nghanh):
        super().__init__(ten, tuoi, gioi_tinh, dia_chi)
        self.__nghanh=nghanh
    def __str__(self):
        return f"{super().__str__()}|nganh:{self.__nghanh}|"
    def to_dict(self):
        d=super().to_dict()
        d["nghanh"]=self.__nghanh
        return d
    @classmethod
    def from_dict(cls, d):
        return cls(d["ho_ten"],d["tuoi"],d["gioi_tinh"],d["dia_chi"],d["nghanh"])
class NhanVien(CanBo):
    def __init__(self, ten, tuoi,gioi_tinh, dia_chi,cong_viec):
        super().__init__(ten, tuoi, gioi_tinh, dia_chi)
        self.__cong_viec=cong_viec
    def __str__(self):
        return f"{super().__str__()}|cong viec:{self.__cong_viec}"
    def to_dict(self):
        d=super().to_dict()
        d["cong viec"]=self.__cong_viec
        return d
    @classmethod
    def from_dict(cls, d):
        return cls(d["ho_ten"],d["tuoi"],d["gioi_tinh"],d["dia_chi"],d["cong viec"])
class Bacerror(Exception):
    def __init__(self,bac):
        self.bac=bac
        super().__init__(f"bac sai (0-10)")
class QuanLycaulacbo:
        def __init__(self):
            self.__ds_can_bo=[]
        def thong_tin_chung(self):
            ten=input("nhap ten: ")
            tuoi=int(input("nhap tuoi: "))
            gioi_tinh=input("nhap gioi tin: ")
            dia_chi=input("nhap dia chi: ")
            return ten,tuoi,gioi_tinh,dia_chi
        def add(self):
            print("\n── THÊM CÁN BỘ MỚI ──")
            print("  1. Công nhân")
            print("  2. Kỹ sư")
            print("  3. Nhân viên")
            loai = int(input("  Chọn loại (1/2/3): "))
            ten, tuoi, gioi_tinh, dia_chi = self.thong_tin_chung()
            if loai==1:
                bac=int(input("nhap bac (0-10): "))
                cn=Congnhan(ten, tuoi, gioi_tinh, dia_chi,bac) 
                self.__ds_can_bo.append(cn)     
            elif loai==2:
                nghanh=input("nghanh: ")
                ks=Kysu(ten, tuoi, gioi_tinh, dia_chi,nghanh)
                self.__ds_can_bo.append(ks)
            elif loai==3:
                congviec=input("nhap cong viec: ")
                nv=NhanVien(ten, tuoi, gioi_tinh, dia_chi,congviec)
                self.__ds_can_bo.append(nv)
        def tim_kiem(self):
            ten = input("nhap ten can tim: ").strip().lower()
            found = False
            for cb in self.__ds_can_bo:
                if ten == cb.ten_getter().lower(): 
                    print(cb)
                    found = True
            if not found:
                print("Không tìm thấy!")
        def hien_thi(self):
            for cb in self.__ds_can_bo:
                print(cb)  
        def quit(self):
            print("\n nhan 0 de thoat 1 de quay lai")
            quit=int(input("nhap so: "))       
            if quit==1:
                return True
            if quit==0:
                return False    
        def chay(self):
                A=True
                while A:
                     print("\n╔══════════════════════════╗")
                     print("║   QUẢN LÝ CÁN BỘ       ║")
                     print("╠══════════════════════════╣")
                     print("║  1. Thêm mới cán bộ     ║")
                     print("║  2. Tìm kiếm theo tên   ║")
                     print("║  3. Hiển thị danh sách   ║")
                     print("║  4. Thoát                ║")
                     print("╚══════════════════════════╝")
                     n=int(input("nhap lua chon:"))
                     if n==1:
                         num=int(input("so can bo muon nhap: "))
                         for i in range (num):
                            self.add()
                         data=[cb.to_dict() for cb in self.__ds_can_bo]
                         with open("canbo.json","w",encoding="utf-8") as f:
                             json.dump(data,f,ensure_ascii=False,indent=2)
                         A=self.quit()
                     elif n==2:
                         self.tim_kiem()
                         A=self.quit()
                     elif n==3:
                         self.hien_thi()
                         A=self.quit()
                     elif n==4:
                        break
                     
if __name__=="__main__":
    a=QuanLycaulacbo()
    a.chay()
with open("canbo.json","r",encoding="utf-8") as f:
    raw = json.load(f)
ds_loaded = []
for d in raw:
    loai = d.get("loai")
    if loai == "Congnhan":
        ds_loaded.append(Congnhan.from_dict(d))
    elif loai == "Kysu":
        ds_loaded.append(Kysu.from_dict(d))
    elif loai == "NhanVien":
        ds_loaded.append(NhanVien.from_dict(d))
for cb in ds_loaded:
    print(cb)




