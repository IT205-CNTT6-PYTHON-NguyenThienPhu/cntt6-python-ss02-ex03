# phần 1: phân tích và thiết kế giải pháp
# input: họ tên (chuỗi), tuổi (số nguyên).
# output: báo lỗi hoặc in ra phiếu khám bệnh.
# đề xuất giải pháp: dùng hàm strip() để kiểm tra tên toàn dấu cách. dùng lệnh if để chặn lỗi trước. nếu không có lỗi, dùng if-elif-else lồng bên trong để phân luồng bệnh nhân.
# thiết kế thuật toán (pseudocode):
# 1. nhập tên và tuổi.
# 2. kiểm tra: nếu tên rỗng hoặc tuổi < 0 hoặc tuổi > 150 -> in lỗi và dừng.
# 3. nếu dữ liệu đúng: 
#    - tuổi < 6: ưu tiên nhi.
#    - tuổi >= 80: ưu tiên lão khoa.
#    - còn lại: khám thường.

name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi của bệnh nhân: "))

if name.strip() == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
    print("Họ và tên:", name)
    print("Tuổi:", age)
    if age < 6:
        print("Kết quả phân luồng: ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi")
    elif age >= 80:
        print("Kết quả phân luồng: ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa")
    else:
        print("Kết quả phân luồng: KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh")