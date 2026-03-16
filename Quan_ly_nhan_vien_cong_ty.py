import json
# Hàm hiển thị Menu
def Menu():
    print("-------QUAN LY NHAN VIEN - 2024--------")
    print("---------------------------------------")
    print("---------------------------------------")
    print("1. Nhập thông tin nhân viên")
    print("2. Cập nhật thông tin nhân viên")
    print("3. Hiển thị danh sách nhân viên")
    print("4. Xóa thông tin nhân viên")
    print("5. Nhân viên lương cao nhất")
    print("6. Nhân viên lương thấp nhất")
    print("7. Số ngày nhân viên đã nghỉ")
    print("8. Hiển thị nhân viên nghỉ")
    print("9. Gửi thông báo đến nhân viên")
    print("10. Nhập danh sách nhân viên vào tệp")
    print("11. Tìm kiếm nhân viên theo mã nhân viên")
    print("12. Cập nhật thời gian làm việc của nhân viên")
    print("13. Hiển thị thời gian làm việc của nhân viên")
    print("14. Tiền thưởng nhân viên")
    print("15. Tổng số lương nhân viên được nhận ")
    print("16. Báo cáo tổng kết tháng của nhân viên")
    print("17. Phạt nhân viên vi phạm nội quy công ty ")
    print("18. Tăng lương cho nhân viên")
    print("19. Đơn xin nghỉ việc của nhân viên")
    print("20. Hợp đồng lao động ")
    print("21. Nhập thông tin tài khoản ngân hàng của nhân viên")
    print("22. Cập nhật thông tin ngân hàng của nhân viên")
    print("23. Xem thông tin ngân hàng của nhân viên")
    print("24. Thời gian chấm công của nhân viên")
    print("0. Thoát")
    Lua_chon = int(input("Lựa chọn chức năng: "))
    return Lua_chon

# Hàm nhập thông tin nhân viên
def Nhap_Thong_Tin_Nhan_Vien(danh_sach_nhan_vien):
    print("Nhập thông tin nhân viên:")
    thong_tin = {}
    Ma_NV = input("Nhập mã nhân viên: ")
    thong_tin['MaNhanVien'] = Ma_NV
    thong_tin['HoTen'] = input("Nhập họ tên nhân viên: ")
    thong_tin['PhongBan'] = input("Nhập tên phòng ban nhân viên: ")
    thong_tin['Luong'] = float(input("Nhập hệ số lương của nhân viên: "))
    thong_tin['NgayNghi'] = 0
    thong_tin['TienThuong'] = 0
    thong_tin['ThoiGianLamViec'] = 0
    thong_tin['SoLanViPham'] = 0
    thong_tin['TienPhat'] = 0
    danh_sach_nhan_vien.append(thong_tin)
    print("Thông tin nhân viên đã thêm thành công")

# Hàm hiển thị danh sách nhân viên
def Hien_Thi_Danh_Sach_Nhan_Vien(danh_sach_nhan_vien):
    print("Danh sách nhân viên hiện tại")
    print("{:<8} {:<18} {:<16} {:<35}".format('MaNhanVien', 'HoTen', 'PhongBan', 'Luong'))
    
    if len(danh_sach_nhan_vien) == 0:
        print("Không tồn tại nhân viên nào trong danh sách!")
    else:
        for nhan_vien in danh_sach_nhan_vien:
            print("{:<8} {:<18} {:<16} {:<35}".format(
                nhan_vien['MaNhanVien'], nhan_vien['HoTen'], nhan_vien['PhongBan'], nhan_vien['Luong']
            ))
            
# Hàm xóa thông tin nhân viên
def Xoa_Thong_Tin_Nhan_Vien(danh_sach_nhan_vien):
    print("Xóa thông tin nhân viên:")
    Ma_Nhan_Vien = input("Nhập mã nhân viên cần xóa: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            danh_sach_nhan_vien.remove(nhan_vien)
            print("Xóa thông tin nhân viên thành công!")
            return
    print("Không tồn tại nhân viên cần xóa.")

# Hàm cập nhật thông tin nhân viên
def Cap_Nhat_Thong_Tin_Nhan_Vien(danh_sach_nhan_vien):
    print("Cập nhật thông tin nhân viên")
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            nhan_vien['HoTen'] = input("Cập nhật họ tên nhân viên: ")
            nhan_vien['PhongBan'] = input("Nhập tên phòng ban nhân viên: ")
            nhan_vien['Luong'] = float(input("Nhập hệ số lương của nhân viên: "))
            print("Cập nhật thông tin nhân viên thành công!")
            return
    print("Không tồn tại nhân viên cần cập nhật")

# Hàm tìm nhân viên có lương cao nhất
def  Nhan_Vien_Luong_Cao_Nhat(danh_sach_nhan_vien):
    if len(danh_sach_nhan_vien) == 0:
        print("Không tồn tại nhân viên nào trong danh sách!")
        return

    max_luong_nhan_vien = danh_sach_nhan_vien[0]  

    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['Luong'] > max_luong_nhan_vien['Luong']:
            max_luong_nhan_vien = nhan_vien

    print("Nhân viên có lương cao nhất là:")
    print("{:<8} {:<18} {:<16} {:<35}".format('MaNhanVien', 'HoTen', 'PhongBan', 'Luong'))
    print("{:<8} {:<18} {:<16} {:<35}".format(
        max_luong_nhan_vien['MaNhanVien'], max_luong_nhan_vien['HoTen'], max_luong_nhan_vien['PhongBan'], max_luong_nhan_vien['Luong']
    ))

#Hàm in ra nhân viên lương thấp nhất
def  Nhan_Vien_Luong_Thap_Nhat(danh_sach_nhan_vien):
    if len(danh_sach_nhan_vien) == 0:
        print("Không tồn tại nhân viên nào trong danh sách!")
        return
    min_luong_nhan_vien = danh_sach_nhan_vien[0]    

    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['Luong'] < min_luong_nhan_vien['Luong']:
            min_luong_nhan_vien = nhan_vien

    print("Nhân viên có lương thấp nhất là:")
    print("{:<8} {:<18} {:<16} {:<35}".format('MaNhanVien', 'HoTen', 'PhongBan', 'Luong'))
    print("{:<8} {:<18} {:<16} {:<35}".format(
        min_luong_nhan_vien['MaNhanVien'], min_luong_nhan_vien['HoTen'], min_luong_nhan_vien['PhongBan'], min_luong_nhan_vien['Luong']
    ))

#Hàm cho biết ngày nghỉ của nhân viên
def Cap_Nhat_Ngay_Nghi(danh_sach_nhan_vien):
    print("Cập nhật ngày nghỉ của nhân viên:")
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            so_ngay_nghi = int(input("Nhập số ngày nghỉ đã sử dụng: "))
            nhan_vien['NgayNghi'] += so_ngay_nghi
            print(f"Đã cập nhật số ngày nghỉ của nhân viên: {nhan_vien['NgayNghi']} ngày")
            return
    print("Không tồn tại nhân viên cần cập nhật.")
def Hien_Thi_Danh_Sach_Nhan_Vien_Da_Nghi(danh_sach_nhan_vien):
    print("Danh sách nhân viên đã nghỉ:")
    print("{:<8} {:<18} {:<10}".format('MaNhanVien', 'HoTen', 'SoNgayNghi'))

    co_nhan_vien_nghi = False
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['NgayNghi'] > 0:
            print("{:<8} {:<18} {:<10}".format(nhan_vien['MaNhanVien'], nhan_vien['HoTen'], nhan_vien['NgayNghi']))
            co_nhan_vien_nghi = True
    if not co_nhan_vien_nghi:
        print("Không có nhân viên nào đã nghỉ.")

# Hàm gửi thông báo đến nhân viên
def Gui_Thong_Bao_Nhan_Vien(danh_sach_nhan_vien):
    MaNhanVien = input("Nhập mã nhân viên cần gửi thông báo: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == MaNhanVien:
            thong_bao = input("Nhập nội dung thông báo: ")
            print(f"Thông báo đã được gửi đến nhân viên {nhan_vien['HoTen']} ({nhan_vien['MaNhanVien']}): {thong_bao}")
            return
    print("Không tồn tại nhân viên cần gửi thông báo.")

#Hàm ghi thông tin  vào tệp Nhanvien.json
def Ghi_Vao_Tep(danh_sach_nhan_vien):
    with open("Nhanvien.json",'w',encoding='utf-8') as f1:
        json.dump(danh_sach_nhan_vien,f1,ensure_ascii=False,indent=4)
    print("Du lieu da ghi vao tep!")

# Hàm tìm kiếm nhân viên theo mã nhân viên
def Tim_Kiem_Nhan_Vien_Theo_Ma(danh_sach_nhan_vien):
    print("Tìm kiếm nhân viên theo mã:")
    MaNhanVien = input("Nhập mã nhân viên cần tìm: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == MaNhanVien:
            print("Thông tin nhân viên tìm thấy:")
            print("{:<8} {:<18} {:<16} {:<10}".format('MaNhanVien', 'HoTen', 'PhongBan', 'Luong'))
            print("{:<8} {:<18} {:<16} {:<10}".format(
                nhan_vien['MaNhanVien'], nhan_vien['HoTen'], nhan_vien['PhongBan'], nhan_vien['Luong']
            ))
            return
    print("Không tìm thấy nhân viên với mã này.")

# Hàm cập nhật thời gian làm việc của nhân viên
def Cap_Nhat_Thoi_Gian_Lam_Viec(danh_sach_nhan_vien):
    print("Cập nhật thời gian làm việc của nhân viên:")
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            so_gio_lam = float(input("Nhập số giờ làm việc: "))
            nhan_vien['ThoiGianLamViec'] += so_gio_lam
            print(f"Thời gian làm việc của nhân viên {nhan_vien['HoTen']} đã được cập nhật thành {nhan_vien['ThoiGianLamViec']} giờ.")
            return
    print("Không tìm thấy nhân viên với mã này.")
    # Hàm hiển thị thời gian làm việc của nhân viên
def Hien_Thi_Thoi_Gian_Lam_Viec(danh_sach_nhan_vien):
    print("Thời gian làm việc của các nhân viên:")
    print("{:<8} {:<18} {:<15}".format('MaNhanVien', 'HoTen', 'ThoiGianLamViec (giờ)'))

    for nhan_vien in danh_sach_nhan_vien:
        print("{:<8} {:<18} {:<15}".format(
            nhan_vien['MaNhanVien'], nhan_vien['HoTen'], nhan_vien['ThoiGianLamViec']
        ))

# Hàm cập nhật tiền thưởng cho nhân viên
def Cap_Nhat_Tien_Thuong(danh_sach_nhan_vien):
    print("Cập nhật tiền thưởng cho nhân viên:")
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            tien_thuong = float(input("Nhập số tiền thưởng: "))
            nhan_vien['TienThuong'] += tien_thuong 
            print(f"Đã cập nhật tiền thưởng của nhân viên {nhan_vien['HoTen']}: {nhan_vien['TienThuong']} VNĐ")
            return
    print("Không tồn tại nhân viên này!.")

#Hàm tổng số lương
def Tong_So_Luong(danh_sach_nhan_vien):
    Tong = 0
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    for nhan_vien in danh_sach_nhan_vien:
         if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            Tong_Luong =nhan_vien['Luong'] + nhan_vien['TienThuong']
            Tong += Tong_Luong
            print(f"Tổng số lương nhân viên được nhận")
            return Tong
    print("Không tồn tại nhân viên này!")
def Hien_Thi_Tien_Luong(danh_sach_nhan_vien):
    Tong = Tong_So_Luong(danh_sach_nhan_vien)
    print (f"Tổng số lương nhân viên được nhận (bao gồm tiền thưởng): {Tong}")

#Hàm báo cáo tổng kết tháng
def Bao_Cao_Tong_Ket_Thang(danh_sach_nhan_vien):
    print("Báo cáo tổng kết hàng tháng:")
    thang = input("Nhập vào tháng : ")
    tong_luong = 0
    tong_tien_thuong = 0
    tong_thoi_gian_lam_viec = 0
    so_lan_vi_pham = 0

    for nhan_vien in danh_sach_nhan_vien:
        tong_luong += nhan_vien.get('Luong')
        tong_tien_thuong += nhan_vien.get('TienThuong')
        tong_thoi_gian_lam_viec += nhan_vien.get('ThoiGianLamViec')
        so_lan_vi_pham += nhan_vien.get('SoLanViPham')

    print(f"Báo cáo tháng {thang}:")
    print(f"Tổng lương chi trả: {tong_luong} VND")
    print(f"Tổng tiền thưởng: {tong_tien_thuong} VND")
    print(f"Tổng thời gian làm việc: {tong_thoi_gian_lam_viec} giờ")
    print(f"Tổng số vi phạm nội quy: {so_lan_vi_pham} lần")

#Hàm xử lí nhân viên vi phạm nội quy
def Xu_Ly_Vi_Pham(danh_sach_nhan_vien):
    print("Xử lý vi phạm nội quy:")
    MaNhanVien = input("Nhập mã nhân viên vi phạm: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == MaNhanVien:
            so_lan_vi_pham = int(input("Nhập số lần vi phạm: "))
            tien_phat = float(input("Nhập số tiền phạt cho mỗi lần vi phạm: "))
            nhan_vien['SoLanViPham'] += so_lan_vi_pham
            nhan_vien['TienPhat'] += so_lan_vi_pham * tien_phat
            nhan_vien['Luong'] -= nhan_vien['TienPhat'] 

            print(f"Nhân viên {nhan_vien['HoTen']} đã bị trừ {nhan_vien['TienPhat']} đồng do vi phạm nội quy.")
            return
    print("Không tìm thấy nhân viên với mã đã nhập.")

#Hàm tăng lương
def Tang_Luong(danh_sach_nhan_vien):
    ma_nhan_vien = input("Nhập mã nhân viên cần tăng lương: ")
    ti_le_tang = float(input("Nhập tỷ lệ tăng lương (phần trăm): "))
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == ma_nhan_vien:
            luong_cu = nhan_vien['Luong']
            nhan_vien['Luong'] += nhan_vien['Luong'] * (ti_le_tang / 100)
            print(f"Đã tăng lương cho nhân viên {ma_nhan_vien}. Lương cũ: {luong_cu:.2f}, Lương mới: {nhan_vien['Luong']:.2f}")
            return
    print("Không tìm thấy nhân viên với mã đã nhập.")

#Hàm xin nghỉ việc
def Don_Xin_Nghi_Viec(danh_sach_nhan_vien):
    print("Đơn xin nghỉ việc:")
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            ly_do = input("Nhập lý do xin nghỉ việc: ")
            ngay_nghi = input("Nhập ngày bắt đầu nghỉ việc: ")
            nhan_vien['DonXinNghi'] = {
                'LyDo': ly_do,
                'NgayNghi': ngay_nghi
            }
            print(f"Đơn xin nghỉ việc của nhân viên {nhan_vien['HoTen']} đã được ghi nhận.")
            return
    print("Không tìm thấy nhân viên với mã đã nhập.")

#Hàm hợp đồng lao động
def Hop_Dong_Lao_Dong(danh_sach_nhan_vien):
    ma_nhan_vien = input("Nhập mã nhân viên: ")
    for nv in danh_sach_nhan_vien:
        if nv['MaNhanVien'] == ma_nhan_vien:
            # Nhập thông tin hợp đồng lao động
            noi_dung_hop_dong = input("Nhập nội dung hợp đồng: ")
            ngay_ky = input("Nhập ngày ký hợp đồng: ")
            thoi_han_hop_dong = input("Nhập thời hạn hợp đồng: ")
            luong_co_ban = input("Nhập lương cơ bản: ")

            # Thêm hợp đồng vào danh sách hợp đồng của nhân viên
            hop_dong = {
                'NoiDungHopDong':noi_dung_hop_dong,
                'NgayKy': ngay_ky,
                'ThoiHanHopDong': thoi_han_hop_dong,
                'LuongCoBan': luong_co_ban
            }

            if 'DanhSachHopDong' not in nv:
                nv['DanhSachHopDong'] = []

            nv['DanhSachHopDong'].append(hop_dong)
            print(f"Đã thêm hợp đồng cho nhân viên {nv['HoTen']}.")
            return
    print("Không tìm thấy nhân viên với mã đã nhập.")


# Hàm nhập thông tin tài khoản cho nhân viên
def Tai_khoan(danh_sach_nhan_vien):
    ma_nhan_vien = input("Nhập mã nhân viên: ")
    ho_ten = input("Nhập họ tên nhân viên: ")
    so_tai_khoan = input("Nhập số tài khoản ngân hàng: ")
    ten_ngan_hang = input("Nhập tên ngân hàng: ")

    nhan_vien = {
        'MaNhanVien': ma_nhan_vien,
        'HoTen': ho_ten,
        'SoTaiKhoan': so_tai_khoan,
        'TenNganHang': ten_ngan_hang
    }
    danh_sach_nhan_vien.append(nhan_vien)
    print(f"Nhân viên {ho_ten} đã được thêm vào danh sách.")


# Hàm xem thông tin
def Xem_Thong_Tin_Ngan_Hang(danh_sach_nhan_vien):
    print("Thông tin ngân hàng:")
    for nhan_vien in danh_sach_nhan_vien:
        print(f"Nhân viên: {nhan_vien['HoTen']}")
        if 'ThongTinNganHang' in nhan_vien:
            print(f"Số tài khoản: {nhan_vien['ThongTinNganHang']['SoTaiKhoan']}, Ngân hàng: {nhan_vien['ThongTinNganHang']['TenNganHang']}")
        else:
            print("Chưa có thông tin ngân hàng.")


# Hàm cập nhật thông tin ngân hàng
def Cap_Nhat_Thong_Tin_Ngan_Hang(danh_sach_nhan_vien):
    print("Cập nhật thông tin ngân hàng:")
    Ma_Nhan_Vien = input("Nhập mã nhân viên: ")
    
    for nhan_vien in danh_sach_nhan_vien:
        if nhan_vien['MaNhanVien'] == Ma_Nhan_Vien:
            tai_khoan = input("Nhập số tài khoản ngân hàng mới: ")
            ngan_hang = input("Nhập tên ngân hàng mới: ")
  
            nhan_vien['ThongTinNganHang'] = {
                'SoTaiKhoan': tai_khoan,
                'TenNganHang': ngan_hang
            }
            
            print(f"Thông tin ngân hàng cho nhân viên {nhan_vien['HoTen']} đã được cập nhật.")
            return
            
    print("Không tìm thấy nhân viên với mã đã nhập.")


#Hàm chấm công
def Ghi_Nhan_Thoi_Gian_Vao_Ra(danh_sach_nhan_vien):
    ma_nhan_vien = input("Nhập mã nhân viên: ")

    for nv in danh_sach_nhan_vien:
        if nv['MaNhanVien'] == ma_nhan_vien:
            thoi_gian_vao = input("Nhập thời gian vào: ")
            thoi_gian_ra = input("Nhập thời gian ra: ")

            if 'ThoiGianVaoRa' not in nv:
                nv['ThoiGianVaoRa'] = []
            nv['ThoiGianVaoRa'].append({'ThoiGianVao': thoi_gian_vao, 'ThoiGianRa': thoi_gian_ra})
            print(f"Đã ghi nhận thời gian vào và ra cho nhân viên {nv['HoTen']}.")
            return

    print("Không tìm thấy nhân viên với mã đã nhập.")

    # Hiển thị thông tin thời gian vào ra
    for nv in danh_sach_nhan_vien:
        print(f"Nhân viên: {nv['HoTen']}")
    if 'ThoiGianVaoRa' in nv:
        for ghi_nhan in nv['ThoiGianVaoRa']:
            print(f"Thời gian vào: {ghi_nhan['ThoiGianVao']}, Thời gian ra: {ghi_nhan['ThoiGianRa']}")

# Chương trình chính
if __name__ == "__main__":
    danh_sach_nhan_vien = []
    while True:
        Lua_chon = Menu()
        if Lua_chon == 0:
            break
        elif Lua_chon == 1:
            Nhap_Thong_Tin_Nhan_Vien(danh_sach_nhan_vien)
        elif Lua_chon == 2:
            Cap_Nhat_Thong_Tin_Nhan_Vien(danh_sach_nhan_vien)
        elif Lua_chon == 3:
            Hien_Thi_Danh_Sach_Nhan_Vien(danh_sach_nhan_vien)
        elif Lua_chon == 4:
            Xoa_Thong_Tin_Nhan_Vien(danh_sach_nhan_vien)
        elif Lua_chon == 5:
            Nhan_Vien_Luong_Cao_Nhat(danh_sach_nhan_vien)
        elif Lua_chon == 6:
            Nhan_Vien_Luong_Thap_Nhat(danh_sach_nhan_vien)
        elif Lua_chon == 7:
            Cap_Nhat_Ngay_Nghi(danh_sach_nhan_vien)
        elif Lua_chon == 8:
            Hien_Thi_Danh_Sach_Nhan_Vien_Da_Nghi(danh_sach_nhan_vien)
        elif Lua_chon == 9:
            Gui_Thong_Bao_Nhan_Vien(danh_sach_nhan_vien)
        elif Lua_chon == 10:
            Ghi_Vao_Tep(danh_sach_nhan_vien)
        elif Lua_chon == 11:
            Tim_Kiem_Nhan_Vien_Theo_Ma(danh_sach_nhan_vien)
        elif Lua_chon == 12:
            Cap_Nhat_Thoi_Gian_Lam_Viec(danh_sach_nhan_vien)
        elif Lua_chon == 13:
            Hien_Thi_Thoi_Gian_Lam_Viec(danh_sach_nhan_vien)
        elif Lua_chon == 14:
            Cap_Nhat_Tien_Thuong(danh_sach_nhan_vien)
        elif Lua_chon == 15:
            Hien_Thi_Tien_Luong(danh_sach_nhan_vien)
        elif Lua_chon == 16:
            Bao_Cao_Tong_Ket_Thang(danh_sach_nhan_vien)
        elif Lua_chon == 17:
            Xu_Ly_Vi_Pham(danh_sach_nhan_vien)
        elif Lua_chon == 18:
            Tang_Luong(danh_sach_nhan_vien)
        elif Lua_chon == 19:
            Don_Xin_Nghi_Viec(danh_sach_nhan_vien)
        elif Lua_chon == 20:
            Hop_Dong_Lao_Dong(danh_sach_nhan_vien)
        elif Lua_chon == 21:
            Tai_khoan( danh_sach_nhan_vien)
        elif Lua_chon == 22:
            Cap_Nhat_Thong_Tin_Ngan_Hang(danh_sach_nhan_vien)
        elif Lua_chon == 23:
            Xem_Thong_Tin_Ngan_Hang(danh_sach_nhan_vien)
        elif Lua_chon == 24:
            Ghi_Nhan_Thoi_Gian_Vao_Ra(danh_sach_nhan_vien)
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")