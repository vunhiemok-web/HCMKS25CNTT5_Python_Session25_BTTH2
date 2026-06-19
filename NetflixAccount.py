class NetflixAccount:
    """
    Class đại diện cho một tài khoản Netflix.
    Áp dụng đầy đủ OOP: Encapsulation, Class/Static/Instance methods.
    """
    
    # Class Attributes
    platform_name = "Netflix"
    max_profiles = 5  # Giới hạn profile tối đa cho mọi tài khoản
    
    def __init__(self, email: str):
        """
        Khởi tạo tài khoản với email.
        Mật khẩu và Plan được thiết lập riêng qua setter/methods.
        """
        self.email = email
        self.__password = None  # Private attribute (Name Mangling)
        self.__plan = "Basic"   # Private attribute (Name Mangling)
        self.profiles = []      # Danh sách profiles
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Static Method: Kiểm tra định dạng email cơ bản.
        Không phụ thuộc vào instance hay class state.
        """
        return "@" in email and "." in email
    
    @classmethod
    def update_max_profiles(cls, new_limit: int):
        """
        Class Method: Cập nhật giới hạn profile cho TOÀN BỘ class.
        Ảnh hưởng đến tất cả các instance hiện có và sau này.
        """
        if new_limit > 0:
            cls.max_profiles = new_limit
            print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")
        else:
            print("Giới hạn phải lớn hơn 0")
    
    @property
    def password(self) -> str:
        """
        Property (Getter): Bảo mật - chỉ trả về chuỗi ẩn danh.
        Ngăn chặn việc in mật khẩu thật.
        """
        return "********"
    
    @password.setter
    def password(self, new_password: str):
        """
        Setter: Kiểm tra độ dài mật khẩu trước khi gán.
        Sử dụng Name Mangling để lưu trữ an toàn.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password  # Lưu trữ private
    
    @property
    def plan(self) -> str:
        """
        Property read-only: Không cho phép setter bên ngoài
        để tránh gian lận thay đổi gói cước.
        """
        return self.__plan
    
    def add_profile(self, profile_name: str) -> bool:
        """
        Instance Method: Thêm profile mới.
        Kiểm tra giới hạn class attribute.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return False
        self.profiles.append(profile_name)
        print(f"Đã thêm profile: {profile_name}")
        return True
    
    def upgrade_plan(self, new_plan: str):
        """
        Instance Method: Nâng cấp gói cước hợp lệ.
        """
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Đã nâng cấp gói cước thành: {new_plan}")
        else:
            print("Gói cước không hợp lệ. Chỉ chấp nhận: Basic, Standard, Premium")
    
    def display_info(self):
        """
        Instance Method: Hiển thị thông tin tài khoản.
        Mật khẩu được che nhờ @property.
        """
        print("\n=== THÔNG TIN TÀI KHOẢN ===")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")  # Sử dụng getter
        print(f"Plan: {self.plan}")          # Sử dụng getter
        print(f"Profiles ({len(self.profiles)}/{NetflixAccount.max_profiles}): {self.profiles}")
        print("=========================")