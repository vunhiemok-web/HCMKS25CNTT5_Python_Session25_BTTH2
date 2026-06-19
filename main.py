from NetflixAccount import NetflixAccount

def main():
    current_account = None
    
    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix (Admin)")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":  # Đăng ký tài khoản mới
            email = input("Nhập email: ").strip()
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue
                
            while True:
                password = input("Nhập mật khẩu (ít nhất 6 ký tự): ").strip()
                try:
                    account = NetflixAccount(email)
                    account.password = password  # Gọi setter
                    current_account = account
                    print("Đăng ký tài khoản thành công!")
                    break
                except ValueError as e:
                    print(f"Lỗi: {e}. Vui lòng thử lại.")
        
        elif choice == "2":  # Xem thông tin
            if not current_account:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            current_account.display_info()
        
        elif choice == "3":  # Thêm profile
            if not current_account:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            profile_name = input("Nhập tên người xem (ví dụ: Bo Me, Con Gai): ").strip()
            if profile_name:
                current_account.add_profile(profile_name)
        
        elif choice == "4":  # Nâng cấp gói
            if not current_account:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            print("Các gói có sẵn: Basic, Standard, Premium")
            new_plan = input("Nhập gói cước muốn nâng cấp: ").strip().capitalize()
            current_account.upgrade_plan(new_plan)
        
        elif choice == "5":  # Cập nhật chính sách
            try:
                new_limit = int(input("Nhập số lượng Profile tối đa mới: ").strip())
                NetflixAccount.update_max_profiles(new_limit)
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
            break
        
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-6.")

if __name__ == "__main__":
    main()