class HangHoa:
    def __init__(self, ma_hang,nha_sx, ten_hang, gia_ban):
        self.ma_hang = ma_hang
        self.nha_sx = nha_sx
        self.ten_hang = ten_hang
        self.gia_ban = gia_ban
    def __str__(self):
        return f'Ma hang: {self.ma_hang}, Nha san xuat: {self.nha_sx}, Ten hang: {self.ten_hang}, Gia ban: {self.gia_ban}'
class HangThucPham(HangHoa):
    def __init__(self, ma_hang, nha_sx, ten_hang, gia_ban, ngay_sx, ngay_het_han):
        super().__init__(ma_hang, nha_sx, ten_hang, gia_ban)
        self.ngay_sx = ngay_sx
        self.ngay_het_han = ngay_het_han
    def __str__(self):
        return f'{super().__str__()}, Ngay san xuat: {self.ngay_sx}, Ngay het han: {self.ngay_het_han}'
class HangDienMay(HangHoa):
    def __init__(self, ma_hang, nha_sx, ten_hang, gia_ban, tg_baohanh, dien_ap, cong_suat):
        super().__init__(ma_hang, nha_sx, ten_hang, gia_ban)
        self.tg_baohanh = tg_baohanh
        self.dien_ap = dien_ap
        self.cong_suat = cong_suat
    def __str__(self):
        return f'{super().__str__()}, Thoi gian bao hanh: {self.tg_baohanh}, Dien ap: {self.dien_ap}, Cong suat: {self.cong_suat}'
class HangSanhSu(HangHoa):
    def __init__(self, ma_hang, nha_sx, ten_hang, gia_ban, chat_lieu):
        super().__init__(ma_hang, nha_sx, ten_hang, gia_ban)
        self.chat_lieu = chat_lieu
    def __str__(self):
        return f'{super().__str__()}, Chat lieu: {self.chat_lieu}'
A = HangThucPham('TP001', 'Vinamilk', 'Sua tuoi', 20000, '01/01/2024', '01/01/2025')
B = HangDienMay('DM001', 'Samsung', 'Tivi', 10000000, '24 thang', '220V', '100W')
C = HangSanhSu('SS001', 'Bát Tràng', 'Bình hoa', 500000, 'Sứ')
print(A)        
print(B)
print(C)
