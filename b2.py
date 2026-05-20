# Hệ thống đã kiểm tra đúng trường hợp nhưng chương trình không dừng lại do thiếu continue

print (" --- HỆ THỐNG GỪI EMAIL THƯỜNG TẾT -- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân vien số", employee_number, " --- ")

    # Yêu cầu kế toán nhập dữ Liệu
    working_days = int (input ("Nhập số ngày công trong thang: "))

    # Kiểm tra diều kiện
    if working_days == 0:
        print ("CANH BAO: Nhân vien nghi ca thang. Không xet duyet thưong.")
        continue

    bonus_amount = working_days * 200000
    print("-> Đã gui Email: Chuc mung nhan dưoc", bonus_amount, "VND tien thưong!")
    print("-----------------------------------------------\n")

print("Đa hoan tat qua trình duyet thưong cho 3 nhan vien!")
