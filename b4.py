print("---HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI---")
number_employee = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
while number_employee <= 0:
    print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0\n")
    number_employee = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cần cấp phát tiền sản cho {number_employee} nhân sự mới")
print("---CHƯƠNG TRÌNH KẾT THÚC---")


# cách 2
# while True:
#     number_employee = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
#     if number_employee <= 0:
#         print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0\n")
#     else:
#         print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cần cấp phát tiền sản cho {number_employee} nhân sự mới")
#         print("---CHƯƠNG TRÌNH KẾT THÚC---")
#         break

# while True có code ngắn gọn hơn vì toàn bộ xử lý nằm trong một vòng lặp
# while condition dài hơn một chút do phải nhập dữ liệu trước vòng lặp, nhưng dễ hiểu hơn vì điều kiện while new_employee <= 0 gần với ngôn ngữ tự nhiên: “còn sai thì tiếp tục nhập lại”.
        