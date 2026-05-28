# Phân tích và thiết kế giải pháp
# Input
# room_count: số lượng phòng học
# row_count: số hàng ghế
# seat_count: số ghế mỗi hàng
# Output
# In sơ đồ chỗ ngồi bằng dấu *
# Hoặc thông báo lỗi:
# Số lượng phòng học không hợp lệ
# Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này
# Phòng quá lớn. Dừng nhập dữ liệu
# Giải pháp
# Nhập số lượng phòng
# Nếu room_count <= 0 -> kết thúc chương trình
# Dùng vòng lặp for duyệt từng phòng:
# Nhập số hàng và số ghế
# Nếu <= 0 -> bỏ qua phòng
# Nếu > 10 -> dừng chương trình
# Nếu hợp lệ:
# dùng vòng lặp lồng nhau in dấu *
# Pseudocode
# Nhập room_count
# Nếu room_count <= 0:
# In "Số lượng phòng học không hợp lệ"
# Kết thúc
# Lặp từ 1 đến room_count:
# Nhập row_count
# Nhập seat_count
# Nếu row_count <= 0 hoặc seat_count <= 0:
# In "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
# continue
# Nếu row_count > 10 hoặc seat_count > 10:
# In "Phòng quá lớn. Dừng nhập dữ liệu"
# break
# Lặp theo số hàng:
# In "*" theo số ghế

room_count = int(input("Nhập số lượng phòng học: "))
if room_count <=0:
    print("Số lượng phòng học không hợp lệ")
else: 
    for room in range(1,room_count+1):
        print(f"\nPhòng {room}")
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số hàng mỗi ghế: "))
        if row_count <=0 or seat_count<=0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        for i in range(row_count):
            print("*"*seat_count)
