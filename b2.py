saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
===========================================================
Mời bạn nhập chức năng (1-7): 
"""))

    match choice:
        case 7:
            print("Thoát chương trình !!")
            break

        case 1:
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("\nDanh sách sổ tiết kiệm:")
                for i, acc in enumerate(saving_accounts, start=1):
                    print(f"{i}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                          f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                          f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

        case 2:
            print("\nMở sổ tiết kiệm mới:")
            account_id_new = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            customer_name_new = input("Nhập tên khách hàng: ").strip()

            if not customer_name_new:
                print("Tên khách hàng không được để trống")
                continue

            duplicate = False
            for acc in saving_accounts:
                if account_id_new == acc["account_id"]:
                    print("Mã sổ tiết kiệm đã tồn tại!")
                    duplicate = True
                    break

            if duplicate:
                continue

            balance_str = input("Nhập số tiền gửi: ").strip()
            term_str = input("Nhập kỳ hạn gửi theo tháng: ").strip()

            if not balance_str.isdigit() or not term_str.isdigit() or int(balance_str) <= 0 or int(term_str) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            rate_str = input("Nhập lãi suất năm: ").strip()
            if not rate_str.replace(".", "", 1).isdigit() or float(rate_str) <= 0:
                print("Lãi suất không hợp lệ")
                continue

            new_account = {
                "account_id": account_id_new,
                "customer_name": customer_name_new,
                "balance": int(balance_str),
                "term_months": int(term_str),
                "interest_rate": float(rate_str),
                "status": "active"
            }
            saving_accounts.append(new_account)
            print("Mở sổ tiết kiệm mới thành công!")

        case 3:
            update_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

            found = None
            for acc in saving_accounts:
                if update_id == acc["account_id"]:
                    found = acc
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if found["status"] == "closed":
                print("Không thể cập nhật")
                continue

            customer_name_up = input("Nhập tên khách hàng mới: ").strip()
            if not customer_name_up:
                print("Tên khách hàng không được để trống")
                continue

            balance_up_str = input("Nhập số tiền gửi mới: ").strip()
            term_up_str = input("Nhập kỳ hạn mới theo tháng: ").strip()

            if not balance_up_str.isdigit() or not term_up_str.isdigit() or int(balance_up_str) <= 0 or int(term_up_str) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            rate_up_str = input("Nhập lãi suất năm mới: ").strip()
            if not rate_up_str.replace(".", "", 1).isdigit() or float(rate_up_str) <= 0:
                print("Lãi suất không hợp lệ")
                continue

            found["customer_name"] = customer_name_up
            found["balance"] = int(balance_up_str)
            found["term_months"] = int(term_up_str)
            found["interest_rate"] = float(rate_up_str)
            print("Cập nhật thông tin sổ tiết kiệm thành công")

        case 4:
            close_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

            found = None
            for acc in saving_accounts:
                if close_id == acc["account_id"]:
                    found = acc
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue

            found["status"] = "closed"
            print(f"Tất toán sổ tiết kiệm {close_id} thành công!")

        case 5:
            interest_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

            found = None
            for acc in saving_accounts:
                if interest_id == acc["account_id"]:
                    found = acc
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue

            if found["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                continue

            tien_lai = found["balance"] * found["interest_rate"] / 100 * found["term_months"] / 12
            tong_tien = found["balance"] + tien_lai
            print(f"\n--- Kết quả tính lãi dự kiến ---")
            print(f"Khách hàng    : {found['customer_name']}")
            print(f"Số tiền gửi   : {found['balance']:,}đ")
            print(f"Kỳ hạn        : {found['term_months']} tháng")
            print(f"Lãi suất      : {found['interest_rate']}%/năm")
            print(f"Tiền lãi      : {tien_lai:,.0f}đ")
            print(f"Tổng nhận khi đến hạn: {tong_tien:,.0f}đ")

        case 6:
            check_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

            found = None
            for acc in saving_accounts:
                if check_id == acc["account_id"]:
                    found = acc
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue

            if found["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                continue

            actual_months_str = input("Nhập số tháng thực gửi: ").strip()
            if not actual_months_str.isdigit() or int(actual_months_str) <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue

            actual_months = int(actual_months_str)

            if actual_months < found["term_months"]:
                applied_rate = 0.5
                print(f"\n⚠ Rút trước hạn! Áp dụng lãi suất không kỳ hạn: {applied_rate}%/năm")
            else:
                applied_rate = found["interest_rate"]
                print(f"\n✔ Đủ điều kiện hưởng lãi đúng hạn. Áp dụng lãi suất: {applied_rate}%/năm")

            tien_lai_thuc = found["balance"] * applied_rate / 100 * actual_months / 12
            tong_tien_thuc = found["balance"] + tien_lai_thuc
            print(f"\n--- Kết quả ---")
            print(f"Khách hàng         : {found['customer_name']}")
            print(f"Số tiền gửi        : {found['balance']:,}đ")
            print(f"Số tháng thực gửi  : {actual_months} tháng")
            print(f"Lãi suất áp dụng   : {applied_rate}%/năm")
            print(f"Tiền lãi thực nhận : {tien_lai_thuc:,.0f}đ")
            print(f"Tổng tiền thực nhận: {tong_tien_thuc:,.0f}đ")

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")