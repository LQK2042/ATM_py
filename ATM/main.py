import tkinter as tk
from tkinter import Canvas
from tkinter import messagebox, simpledialog
import hashlib
import os
import datetime
from PIL import Image, ImageTk  
import time
def load_accounts(file_path="Accounts.txt"):
    accounts = {}
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            for line in file:
                data = line.strip().split(',')
                if len(data) == 6:
                    id, pin, name, balance, account_type, is_frozen = data
                    accounts[id] = {
                        'pin': pin,
                        'name': name,
                        'balance': float(balance),
                        'type': account_type,
                        'is_frozen': is_frozen == '1'
                    }
    return accounts
def save_accounts(accounts, file_path="Accounts.txt"):
    with open(file_path, 'w') as file:
        for id, account in accounts.items():
            file.write(f"{id},{account['pin']},{account['name']},{account['balance']},{account['type']},{int(account['is_frozen'])}\n")
def create_md5(input_str):
    return hashlib.md5(input_str.encode()).hexdigest()
class ATMApp:  
    def __init__(self, root):
        self.root = root
        self.root.title("ATM Management System")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f0f0")
        self.input_value = None
    # Lưu trữ tài khoản
        self.accounts = load_accounts()
        self.logged_in_account = None
        self.language = "English"  # Mặc định là tiếng Anh
        self.account_type = None
    # Giao diện chọn ngôn ngữ
        self.language_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.language_frame.place(relx=0.502, rely=0.502, anchor="center")
    # Tạo canvas và chèn ảnh nền
        canvas = self.add_background(self.language_frame)
    # Hiển thị tiêu đề
        canvas.create_text(300, 70, text="Chào mừng đến với ATM pybank!", font=("Arial", 22, "bold"), fill="black")
        canvas.create_text(300, 110, text="Welcome to ATM pybank!", font=("Arial", 22, "bold"), fill="black")
        canvas.create_text(300, 160, text="Select Language / Chọn ngôn ngữ", font=("Arial", 18, "bold"), fill="black")
        
        language_button_frame_english = tk.Frame(self.language_frame, bg="#4CAF50",relief="groove")
        language_button_frame_english.place(x=410, y=320)
        english_button = tk.Button(language_button_frame_english, text="English", command=lambda: self.set_language("English"),
                        bg="#4CAF50", fg="white", font=("Arial", 14, "bold"), width=15, height=2
        )
        english_button.pack(expand=True, fill="both")
        english_button.bind("<Enter>", lambda e, b=english_button: b.config(bg="#45a049"))
        english_button.bind("<Leave>", lambda e, b=english_button: b.config(bg="#4CAF50"))

        language_button_frame_vietnamese = tk.Frame(self.language_frame, bg="#4CAF50", relief="groove")
        language_button_frame_vietnamese.place(x=410, y=410)
        vietnamese_button = tk.Button(language_button_frame_vietnamese, text="Tiếng Việt", command=lambda: self.set_language("Vietnamese"),
                        bg="#4CAF50", fg="white", font=("Arial", 14, "bold"), width=15,height=2
        )
        vietnamese_button.pack(expand=True, fill="both")
        vietnamese_button.bind("<Enter>", lambda e, b=vietnamese_button: b.config(bg="#45a049"))
        vietnamese_button.bind("<Leave>", lambda e, b=vietnamese_button: b.config(bg="#4CAF50"))
    def add_background(self, frame):
        """Chèn ảnh nền vào khung."""
        # Tạo một canvas và thêm vào frame
        canvas = tk.Canvas(frame, width=600, height=500)
        canvas.grid(row=0, column=0, rowspan=10, columnspan=10, sticky="nsew")  # Thay pack bằng grid
        # Tạo ảnh nền từ file "background.jpg"
        self.bg_image = Image.open("background.jpg")
        self.bg_image = self.bg_image.resize((600, 500))  # Resize ảnh cho phù hợp
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        # Chèn ảnh nền vào canvas
        canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        return canvas
    def set_language(self, language):
        self.language = language
        self.language_frame.pack_forget()
        self.show_account_type_selection()
    def show_account_type_selection(self): 
    # Ẩn frame đăng nhập (nếu có)
        if hasattr(self, 'login_frame'):
            self.login_frame.pack_forget()  
    # Tạo frame mới cho loại tài khoản
        self.account_type_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.account_type_frame.place(relx=0.502, rely=0.502, anchor="center")
    # Thêm background bằng hàm add_background
        canvas = self.add_background(self.account_type_frame)
    # Thêm tiêu đề vào canvas
        canvas.create_text(300, 70, text="Welcome to ATM pybank!" if self.language == "English" else "Chào mừng đến với ATM pybank!",
                            font=("Arial", 22, "bold"), fill="black")

        canvas.create_text(300, 130, text="Select Account Type:" if self.language == "English" else "Chọn loại tài khoản:",
                       font=("Arial", 20, "bold"), fill="black")
    # Tạo frame cho nút Admin
        language_button_frame_admin = tk.Frame(self.account_type_frame, bg="#4CAF50", relief="groove")
        language_button_frame_admin.place(x=410, y=320)  # Đặt vị trí phù hợp

        admin_button = tk.Button(language_button_frame_admin,text="Admin" if self.language == "English" else "Quản trị viên",
                command=lambda: self.set_account_type("Admin"), bg="#4CAF50", fg="white", font=("Arial", 14, "bold"), width=15, height=2
        )
        admin_button.pack(expand=True, fill="both")
        admin_button.bind("<Enter>", lambda e, b=admin_button: b.config(bg="#45a049"))
        admin_button.bind("<Leave>", lambda e, b=admin_button: b.config(bg="#4CAF50"))

        language_button_frame_user = tk.Frame(self.account_type_frame, bg="#4CAF50", relief="groove")
        language_button_frame_user.place(x=410, y=410)  # Đặt vị trí phù hợp
        user_button = tk.Button(language_button_frame_user, text="User" if self.language == "English" else "Người dùng",
                command=lambda: self.set_account_type("user"), bg="#4CAF50", fg="white", font=("Arial", 14, "bold"), width=15, height=2
        )
        user_button.pack(expand=True, fill="both")
        user_button.bind("<Enter>", lambda e, b=admin_button: b.config(bg="#45a049"))
        user_button.bind("<Leave>", lambda e, b=admin_button: b.config(bg="#4CAF50"))
    def set_account_type(self, account_type):
        self.account_type = account_type
        self.account_type_frame.pack_forget()
        self.show_login()
    def show_login(self):
    # Tạo frame đăng nhập
        self.login_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.login_frame.place(relx=0.502, rely=0.502, anchor="center")  # Khung login nằm giữa
    # Thêm ảnh nền vào frame đăng nhập
        canvas = self.add_background(self.login_frame)
        canvas.create_text(300, 70, text="Welcome to ATM pybank!" if self.language == "English" else "Chào mừng đến với ATM pybank!",
                            font=("Arial", 22, "bold"), fill="black")
    # Thêm tiêu đề "Login" lên canvas
        canvas.create_text(300, 120, text="Login to your account!" if self.language == "English" else "Đăng nhập vào tài khoản của bạn!",
                       font=("Arial", 20, "bold"), fill="black")
    # Thêm các thành phần giao diện
        canvas.create_text(308, 173 , text="Account Number:" if self.language == "English" else "Số Tài Khoản:",
                       font=("Arial", 18, "bold"), fill="black")
        canvas.create_text(308, 267 , text="PIN:" if self.language == "English" else "Mã PIN:",
                       font=("Arial", 18, "bold"), fill="black")
    # Cấu hình cột
        for i in range(5):  # Giả sử có 5 cột
            self.login_frame.grid_columnconfigure(i, weight=1)  # Căn đều các cột

    # Tạo và đặt Entry vào giữa
        self.account_entry = tk.Entry(self.login_frame, font=("Arial", 12), bd=5, relief="sunken", width=25)
        self.account_entry.grid(row=4, column=2, pady=10, sticky="ew")  # Cột giữa là 2
        self.pin_entry = tk.Entry(self.login_frame, show="*", font=("Arial", 12),bd = 5, relief="sunken", width=25)
        self.pin_entry.grid(row=5, column=2, pady=10, sticky="ew")



        login_button_frame = tk.Frame(self.login_frame, bg="#4CAF50", relief="groove")
        login_button_frame.place(x=210, y=360)  # Đặt vị trí phù hợp
        login_button = tk.Button(login_button_frame, text="Login" if self.language == "English" else "Đăng nhập",
                command=self.login, bg="#4CAF50", fg="white", font=("Arial", 14, "bold"), width=15, height=2
        )
        login_button.pack(expand=True, fill="both")
        login_button.bind("<Enter>", lambda e, b=login_button: b.config(bg="#45a049"))
        login_button.bind("<Leave>", lambda e, b=login_button: b.config(bg="#4CAF50"))
        
    def show_custom_error(self, title, message):
        error_window = tk.Toplevel(self.root)
        error_window.title(title)
        error_window.geometry("500x310")
        error_window.configure(bg="#ffcccc")  # Màu nền của cửa sổ thông báo lỗi
    # Tiêu đề của cửa sổ
        title_label = tk.Label(error_window, text=title, font=("Arial", 18, "bold"), fg="red", bg="#ffcccc")
        title_label.pack(pady=10)
    # Nội dung thông báo lỗi
        message_label = tk.Label(error_window, text=message, font=("Arial", 14), fg="black", bg="#ffcccc", wraplength=330)
        message_label.pack(pady=10)
    # Nút đóng cửa sổ
        close_button = tk.Button(error_window, text="Close", font=("Arial", 12), command=error_window.destroy, bg="#ff6666", fg="white", width= 20, height=2)
        close_button.pack(pady=50)
    # Cửa sổ thông báo lỗi sẽ tự động đóng sau 5 giây
        error_window.after(5000, error_window.destroy)
    def login(self):
        # Lấy thông tin tài khoản và mã PIN từ giao diện
        account_id = self.account_entry.get()
        pin = self.pin_entry.get()
        hashed_pin = create_md5(pin)
        # Kiểm tra thông tin đăng nhập của admin
        if self.account_type == 'Admin':
            if account_id == 'admin' and pin == 'admin':
                self.login_frame.pack_forget()
                self.logged_in_account = {'name': 'Admin', 'type': 'Admin'}
                self.show_admin_menu()
            else:
                self.show_custom_error("Login Failed" if self.language == "English" else "Đăng nhập thất bại", 
                                    "Invalid admin credentials." if self.language == "English" else "Thông tin đăng nhập quản trị viên không hợp lệ.")
        else:
            # Kiểm tra thông tin đăng nhập của người dùng
            account = self.accounts.get(account_id)
            if account and account['pin'] == hashed_pin:
                if account['is_frozen']:
                    self.show_custom_error("Account Frozen" if self.language == "English" else "Tài khoản bị đóng băng", 
                                        "This account is frozen. Please contact customer service." if self.language == "English" else "Tài khoản này đã bị đóng băng. Vui lòng liên hệ dịch vụ khách hàng.")
                else:
                    self.login_frame.pack_forget()
                    self.logged_in_account = account
                    self.logged_in_account['id'] = account_id
                    self.show_user_menu()
            else:
                self.show_custom_error("Login Failed" if self.language == "English" else "Đăng nhập thất bại", 
                                    "Invalid account number or PIN." if self.language == "English" else "Số tài khoản hoặc mã PIN không đúng.")

    def show_user_menu(self):
    # Ẩn frame login trước đó
        if hasattr(self, 'login_frame'):
            self.login_frame.pack_forget()

    # Tạo frame cho menu người dùng
        self.user_menu_frame = tk.Frame(self.root, bg="#f5f5f5")
        self.user_menu_frame.place(relx=0.502, rely=0.502, anchor="center")
        # Thêm background bằng hàm add_background
        canvas = self.add_background(self.user_menu_frame)

    # Tiêu đề chào mừng người dùng
        canvas.create_text(
            300, 110,
            text=f"Welcome, {self.logged_in_account['name']}" if self.language == "English" else f"Xin chào, {self.logged_in_account['name']}",
            font=("Arial", 18, "bold")
        )
    # Các nút chức năng người dùng
        button_style = {
            "font": ("Arial", 14),
            "bg": "#4CAF50",  # Màu nền nút
            "fg": "white",  # Màu chữ
            "relief": "groove",
            "width": 20,
            "height": 2
        }
    # Danh sách các nút và chức năng
        buttons = [
            ("View Balance" if self.language == "English" else "Xem số dư", self.view_balance, (100, 230)),
            ("Transfer Money" if self.language == "English" else "Chuyển tiền", self.transfer_money, (100, 320)),
            ("Change PIN" if self.language == "English" else "Đổi mã PIN", self.change_pin, (100, 410)),
            ("Withdraw Money" if self.language == "English" else "Rút tiền", self.withdraw_money, (490, 230)),
            ("Deposit Money" if self.language == "English" else "Nạp tiền", self.deposit_money, (490, 320)),
            ("Logout" if self.language == "English" else "Đăng xuất", self.logout, (490, 410))
        ]
    # Tạo các nút và đặt ở các tọa độ cụ thể
        for text, command, position in buttons:
            button = tk.Button(self.user_menu_frame, text=text, command=command, **button_style)
            canvas.create_window(position[0], position[1], window=button)
        # Thêm hiệu ứng hover cho các nút
            button.bind("<Enter>", lambda e, b=button: b.config(bg="#45a049"))
            button.bind("<Leave>", lambda e, b=button: b.config(bg="#4CAF50"))
         
    # Đảm bảo các widget không bị co lại tự động
        self.user_menu_frame.pack_propagate(False)
    def show_admin_menu(self):
        # Ẩn bất kỳ frame nào đang hiển thị trước đó
        if hasattr(self, 'transaction_history_frame'):
            self.transaction_history_frame.pack_forget()
        if hasattr(self, 'admin_menu_frame'):
            self.admin_menu_frame.pack_forget()
        if hasattr(self, 'login_frame'):
            self.login_frame.pack_forget()
    # Tạo một frame mới cho menu quản trị viên
        self.admin_menu_frame = tk.Frame(self.root, bg="#f5f5f5")
        self.admin_menu_frame.place(relx=0.502, rely=0.502, anchor="center")

        canvas = self.add_background(self.admin_menu_frame)
    # Tiêu đề chào mừng quản trị viên
        canvas.create_text(
            300, 110,
            text=f"Welcome, Admin {self.logged_in_account['name']}" if self.language == "English" else f"Xin chào, Quản trị viên {self.logged_in_account['name']}",
            font=("Arial", 18, "bold")
        )
        button_style = {
            "font": ("Arial", 14),
            "bg": "#4CAF50",  # Màu nền nút
            "fg": "white",  # Màu chữ
            "relief": "groove",
            "width": 20,
            "height": 2
        }
    # Danh sách các nút và chức năng
        buttons = [
            ("View Account List" if self.language == "English" else "Xem danh sách tài khoản", self.view_account_list, (490, 230)),
            ("Freeze Account" if self.language == "English" else "Đóng băng tài khoản", self.freeze_account, (100, 230)),
            ("Unfreeze Account" if self.language == "English" else "Mở khóa tài khoản", self.unfreeze_account, (100, 320)),
            ("View Transaction History" if self.language == "English" else "Xem lịch sử giao dịch", self.view_transaction_history, (490, 320)),
            ("Logout" if self.language == "English" else "Đăng xuất", self.logout, (490, 410))
        ]
    # Tạo các nút và gắn vào frame, căn giữa với khoảng cách đều nhau
        for text, command, position in buttons:
            button = tk.Button(self.admin_menu_frame, text=text, command=command, **button_style)
            canvas.create_window(position[0], position[1], window=button)
        # Thêm hiệu ứng hover cho các nút
            button.bind("<Enter>", lambda e, b=button: b.config(bg="#45a049"))
            button.bind("<Leave>", lambda e, b=button: b.config(bg="#4CAF50"))

    # Đảm bảo các widget không bị co lại tự động
        self.admin_menu_frame.pack_propagate(False)
    def show_popup(self, title, message, is_yes_no=False):
    # Tạo một cửa sổ Toplevel mới để hiển thị thông báo
        popup = tk.Toplevel(self.root)
        popup.title(title)
        popup.geometry("500x310")
        popup.configure(bg="#f0f0f0")
    
    # Đảm bảo cửa sổ này không thể thay đổi kích thước
        popup.resizable(False, False)
    
    # Tiêu đề cửa sổ
        header_label = tk.Label(popup, text=title, font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
        header_label.pack(pady=10)
    # Nội dung thông báo
        message_label = tk.Label(popup, text=message, font=("Arial", 12), bg="#f0f0f0", fg="#555")
        message_label.pack(pady=20)
    
        if is_yes_no:
        # Biến để lưu lựa chọn của người dùng
            result = None
        
        # Hàm xử lý khi nhấn nút Yes
            def on_yes():
                nonlocal result
                result = True
                popup.destroy()

        # Hàm xử lý khi nhấn nút No
            def on_no():
                nonlocal result
                result = False
                popup.destroy()

        # Nút Yes
            yes_button = tk.Button(popup, text="Yes" if self.language == "English" else "Có", command=on_yes, font=("Arial", 12), bg="#4CAF50", fg="white", relief="flat", width=15, height=2)
            yes_button.pack(side="left", padx=20, pady=10)

        # Nút No
            no_button = tk.Button(popup, text="No" if self.language == "English" else "Không", command=on_no, font=("Arial", 12), bg="#f44336", fg="white", relief="flat", width=15, height=2)
            no_button.pack(side="right", padx=20, pady=10)

        # Hiển thị cửa sổ popup
            popup.grab_set()  # Ngăn người dùng tương tác với các cửa sổ khác khi popup đang mở
            popup.wait_window()  # Chờ cho đến khi cửa sổ popup bị đóng

            return result  # Trả về giá trị True hoặc False tùy thuộc vào lựa chọn của người dùng
    
        else:
        # Nếu chỉ hiển thị thông báo đơn giản (không phải Yes/No)
        # Nút đóng cửa sổ
            close_button = tk.Button(popup, text="Close" if self.language == "English" else "Đóng", command=popup.destroy,
                                 font=("Arial", 12), bg="#4CAF50", fg="white", relief="flat", width=15, height=2)
            close_button.pack(pady=10)

        # Hiển thị cửa sổ popup
            popup.grab_set()  # Ngăn người dùng tương tác với các cửa sổ khác khi popup đang mở
            popup.wait_window()  # Chờ cho đến khi cửa sổ popup bị đóng
    def view_balance(self):
        balance = self.logged_in_account['balance']
        balance_message = f"Your current balance is: {int(balance):,} VND" if self.language == "English" else f"Số dư hiện tại của bạn là: {int(balance):,} VND"
    
    # Sử dụng show_popup thay cho messagebox.showinfo
        self.show_popup("Balance" if self.language == "English" else "Số dư", balance_message)
    def show_input_popup(self, title, message, default_value=None, show =None):
    # Tạo cửa sổ Toplevel mới
        popup = tk.Toplevel(self.root)
        popup.title(title)
        popup.geometry("400x200")
        popup.configure(bg="#f0f0f0")
    
    # Đảm bảo cửa sổ không thể thay đổi kích thước
        popup.resizable(False, False)
    
    # Tiêu đề của cửa sổ
        header_label = tk.Label(popup, text=title, font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
        header_label.pack(pady=10)
    
    # Nội dung thông báo
        message_label = tk.Label(popup, text=message, font=("Arial", 14), bg="#f0f0f0", fg="#555")
        message_label.pack(pady=10)
    
    # Ô nhập liệu
        entry = tk.Entry(popup, font=("Arial", 14), width=20, show=show)
        if default_value:
            entry.insert(0, default_value)  # Chèn giá trị mặc định vào ô nhập
        entry.pack(pady=10)

    # Nút OK để xác nhận và đóng cửa sổ
        def on_ok():
            input_value = entry.get()  # Lấy giá trị từ ô nhập liệu
            popup.destroy()  # Đóng cửa sổ
            self.input_value = input_value  # Lưu giá trị nhập vào để sử dụng sau

        ok_button = tk.Button(popup, text="OK", command=on_ok, font=("Arial", 12), bg="#4CAF50", fg="white", relief="flat", width=15, height=2)
        ok_button.pack(pady=10)

    # Hiển thị cửa sổ popup
        popup.grab_set()  # Ngăn người dùng tương tác với các cửa sổ khác khi popup đang mở
        popup.wait_window()  # Chờ cho đến khi cửa sổ popup bị đóng

        return self.input_value  # Trả về giá trị nhập từ người dùng
    def withdraw_money(self):
        amount_str = self.show_input_popup("Withdraw" if self.language == "English" else "Rút tiền", 
                                   "Enter amount to withdraw:" if self.language == "English" else "Nhập số tiền cần rút:")
        # Kiểm tra nếu người dùng không nhập giá trị hoặc đóng cửa sổ
        if not amount_str:  # amount_str sẽ là None hoặc chuỗi rỗng nếu không nhập
            self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                               "Please enter a valid amount." if self.language == "English" else "Vui lòng nhập số tiền hợp lệ.")
            return  # Không tiếp tục thực hiện khi không có giá trị hợp lệ
    
        try:
        # Chuyển đổi giá trị thành float
            amount = float(amount_str)
        except ValueError:
            self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                               "Please enter a valid number." if self.language == "English" else "Vui lòng nhập một số hợp lệ.")
            return  # Không tiếp tục thực hiện khi giá trị nhập vào không phải là số hợp lệ
        if amount and amount > 0:
            if amount % 10000 != 0:
                self.show_custom_error("Withdraw Failed" if self.language == "English" else "Giao dịch thất bại", "The withdrawal amount must be a multiple of 10,000 VND!" if self.language == "English" else "Số tiền rút phải là bội số của 10.000 VNĐ!")
                return
        
            if self.logged_in_account['type'] == 'Personal':
                fee = 3300
                minimum_balance = 50000
            elif self.logged_in_account['type'] == 'Business':
                fee = amount * 0.5
                minimum_balance = 0
            else:
                self.show_custom_error("Withdraw Failed" if self.language == "English" else "Giao dịch thất bại", "Invalid account type." if self.language == "English" else "Loại tài khoản không hợp lệ.")
                return
        
            if amount <= 5000000 and self.logged_in_account['balance'] - amount - fee >= minimum_balance:
                self.logged_in_account['balance'] -= amount + fee
                save_accounts(self.accounts)
                self.log_transaction(self.logged_in_account['id'], "Withdraw" if self.language == "English" else "Rút tiền", amount)
            
                num500k = int(amount // 500000)
                num100k = int((amount % 500000) // 100000)
                num50k = int(((amount % 500000) % 100000) // 50000)
                num10k = int((((amount % 500000) % 100000) % 50000) // 10000)
            
                self.show_popup("Withdraw Successful" if self.language == "English" else "Rút tiền thành công", "Withdrawal completed successfully." if self.language == "English" else "Rút tiền thành công.")
            
                print_receipt = self.show_popup("Print Receipt" if self.language == "English" else "In biên lai",
                                "Would you like to print a receipt?" if self.language == "English" else "Bạn có muốn in biên lai không?",
                                is_yes_no=True  # Gọi popup Yes/No
                )
            
                if print_receipt:
                    self.show_popup(
                        "Receipt" if self.language == "English" else "Biên lai",
                        (
                            f"Successfully withdrew {int(amount):,} VND\n"
                            f"Details:\n" +
                            (f"500,000 VND notes: {num500k}\n" if num500k > 0 else "") +
                            (f"100,000 VND notes: {num100k}\n" if num100k > 0 else "") +
                            (f"50,000 VND notes: {num50k}\n" if num50k > 0 else "") +
                            (f"10,000 VND notes: {num10k}\n" if num10k > 0 else "") +
                            f"Fee: {fee} VND"
                        ) if self.language == "English" else (
                            f"Rút thành công {int(amount):,} VND\n"
                            f"Chi tiết:\n" +
                            (f"Số tờ 500.000: {num500k}\n" if num500k > 0 else "") +
                            (f"Số tờ 100.000: {num100k}\n" if num100k > 0 else "") +
                            (f"Số tờ 50.000: {num50k}\n" if num50k > 0 else "") +
                            (f"Số tờ 10.000: {num10k}\n" if num10k > 0 else "") +
                            f"Phí: {fee} VND"
                        )
                    )
            else:
                self.show_custom_error(
                    "Withdraw Failed" if self.language == "English" else "Giao dịch thất bại",
                    "Insufficient balance or transaction limit exceeded." if self.language == "English" else "Số dư không đủ hoặc vượt quá giới hạn giao dịch."
                )
            
                self.show_custom_error(
                    "Note" if self.language == "English" else "Lưu ý",
                    f"Minimum balance must be {minimum_balance} VND and transaction fee is {fee} VND." if self.language == "English" else f"Số dư tối thiểu phải là {minimum_balance} VNĐ và giao dịch tối đa là {int(fee):,} VNĐ."
                )
        else:
            self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ", "Please enter a valid amount." if self.language == "English" else "Vui lòng nhập số tiền hợp lệ.")

    def deposit_money(self):
            total_amount_str = self.show_input_popup("Deposit" if self.language == "English" else "Nạp tiền", "Enter the total amount to deposit:" if self.language == "English" else "Nhập tổng số tiền cần nạp:")
            # Kiểm tra nếu người dùng không nhập giá trị hoặc đóng cửa sổ
            if not total_amount_str:  # amount_str sẽ là None hoặc chuỗi rỗng nếu không nhập
                self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                               "Please enter a valid amount." if self.language == "English" else "Vui lòng nhập số tiền hợp lệ.")
                return  # Không tiếp tục thực hiện khi không có giá trị hợp lệ
    
            try:
        # Chuyển đổi giá trị thành float
                total_amount = float(total_amount_str)
            except ValueError:
                self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                               "Please enter a valid number." if self.language == "English" else "Vui lòng nhập một số hợp lệ.")
                return  # Không tiếp tục thực hiện khi giá trị nhập vào không phải là số hợp lệ
            if total_amount and total_amount >= 100000:
                denominations = [500000, 200000, 100000, 50000, 20000, 10000]
                denomination_count = {}
                remaining_amount = total_amount

                for denomination in denominations:
                    if remaining_amount <= 0:
                        break
                    if remaining_amount < denomination:
                        continue
                    count = float(self.show_input_popup("Deposit" if self.language == "English" else "Nạp tiền",
                                                f"Enter number of {denomination} VND notes:" if self.language == "English" else f"Nhập số lượng tờ {denomination} VND:"))
                    if count and count > 0:
                        needed_amount = count * denomination
                        if needed_amount <= remaining_amount:
                            remaining_amount -= needed_amount
                            denomination_count[denomination] = count
                        else:
                            max_count = remaining_amount // denomination
                            denomination_count[denomination] = max_count
                            remaining_amount -= max_count * denomination

                if remaining_amount == 0:
                    self.logged_in_account['balance'] += total_amount
                    save_accounts(self.accounts)
                    self.log_transaction(self.logged_in_account['id'], "Deposit" if self.language == "English" else "Nạp tiền", total_amount)
                    self.show_popup("Deposit" if self.language == "English" else "Nạp tiền",f"Successfully deposited {int(total_amount):,} VND\n" + "\n".join([f"{int(denomination):,} VND: {count} notes" for denomination, count in denomination_count.items()])
                                        if self.language == "English" else f"Nạp thành công {int(total_amount):,} VND\n" + "\n".join([f"{int(denomination):,} VND: {count} tờ" for denomination, count in denomination_count.items()]))             
                else:
                    self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ", "The total amount deposited does not match the expected amount." if self.language == "English" else "Tổng số tiền đã nạp không khớp với số tiền mong muốn.")
            else:
                self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ", "Please enter a valid amount." if self.language == "English" else "Vui lòng nhập số tiền lớn hơn 100000 và là bội số của 10000!.")

    def transfer_money(self):
        recipient_id = self.show_input_popup("Transfer" if self.language == "English" else "Chuyển tiền", "Enter recipient account number:" if self.language == "English" else "Nhập số tài khoản người nhận:")
        if not recipient_id:
            self.show_custom_error(
                    "Transfer Failed" if self.language == "English" else "Chuyển tiền thất bại",
                    "Invalid recipient account." if self.language == "English" else "Tài khoản người nhận không hợp lệ."
                )
            return
        elif recipient_id == self.logged_in_account['id']:
            self.show_custom_error("Transfer Failed" if self.language == "English" else "Chuyển tiền thất bại", "Cannot transfer to your own account." if self.language == "English" else "Không thể chuyển tiền cho chính tài khoản của bạn.")
            return
        elif recipient_id:
            recipient_account = self.accounts.get(recipient_id)
            if not recipient_account:
                self.show_custom_error(
                    "Transfer Failed" if self.language == "English" else "Chuyển tiền thất bại",
                    "Invalid recipient account." if self.language == "English" else "Tài khoản người nhận không hợp lệ."
                )
                return

            if recipient_account['is_frozen']:
                self.show_custom_error(
                    "Transfer Failed" if self.language == "English" else "Chuyển tiền thất bại",
                    "The recipient account is frozen." if self.language == "English" else "Tài khoản người nhận đã bị đóng băng."
                )
                return

            confirm_name = self.show_popup(
                "Confirm Recipient" if self.language == "English" else "Xác nhận người nhận",
                f"Is the recipient's name {recipient_account['name']}?" if self.language == "English" else f"Tên người nhận có phải là {recipient_account['name']}?",
                is_yes_no=True
            )
            if not confirm_name:
                return
        while True:
            amount_trans = self.show_input_popup(
                "Transfer" if self.language == "English" else "Chuyển tiền",
                "Enter amount to transfer:" if self.language == "English" else "Nhập số tiền cần chuyển:"
            )
        # Kiểm tra nếu người dùng không nhập giá trị hoặc đóng cửa sổ
            if not amount_trans:  
                self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                               "Please enter a valid amount." if self.language == "English" else "Vui lòng nhập số tiền hợp lệ.")
                continue  # Tiếp tục vòng lặp để yêu cầu nhập lại
            try:
        # Chuyển đổi giá trị thành float
                amount = float(amount_trans)
            except ValueError:
                self.show_custom_error("Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                               "Please enter a valid number." if self.language == "English" else "Vui lòng nhập một số hợp lệ.")
                continue  # Tiếp tục vòng lặp để yêu cầu nhập lại
        
            if amount <= 5000:
                self.show_custom_error(
                    "Invalid Input" if self.language == "English" else "Dữ liệu không hợp lệ",
                    "Please enter a valid amount." if self.language == "English" else "Vui lòng nhập số tiền lớn hơn 5000."
                )
            else: 
                break

        if recipient_account and recipient_account != self.logged_in_account:
            if self.logged_in_account['balance'] >= amount:
                self.logged_in_account['balance'] -= amount
                recipient_account['balance'] += amount
                save_accounts(self.accounts)
                self.log_transaction(self.logged_in_account['id'], "Transfer Out" if self.language == "English" else "Chuyển đi", amount)
                self.log_transaction(recipient_id, "Transfer In" if self.language == "English" else "Chuyển đến", amount)
                self.show_popup(
                    "Transfer" if self.language == "English" else "Chuyển tiền",
                    f"Successfully transferred {int(amount):,} VND to {recipient_account['name']}" if self.language == "English" else f"Chuyển thành công {int(amount):,} VND tới {recipient_account['name']}"
                )

                print_receipt = self.show_popup(
                    "Print Receipt" if self.language == "English" else "In biên lai",
                    "Would you like to print a receipt?" if self.language == "English" else "Bạn có muốn in biên lai không?",
                    is_yes_no=True
                )
                if print_receipt:
                    self.show_popup(
                        "Receipt" if self.language == "English" else "Biên lai",
                        f"Transferred {int(amount):,} VND to {recipient_account['name']}" if self.language == "English" else f"Đã chuyển {int(amount):,} VND tới {recipient_account['name']}"
                    )
                
                
            else:
                self.show_custom_error(
                    "Transfer Failed" if self.language == "English" else "Chuyển tiền thất bại",
                    "Insufficient balance." if self.language == "English" else "Số dư không đủ."
                )

    def change_pin(self):
        # Nhập mã PIN cũ
        old_pin = self.show_input_popup(
            title="Change PIN" if self.language == "English" else "Đổi mã PIN", message="Enter old PIN:" if self.language == "English" else "Nhập mã PIN cũ:", show="*")
    # Kiểm tra mã PIN cũ có chính xác không
        if not old_pin: 
            self.show_custom_error("Change PIN Failed" if self.language == "English" else "Đổi mã PIN thất bại", "Incorrect old PIN." if self.language == "English" else "Mã PIN cũ không chính xác.")
        elif create_md5(old_pin)== self.logged_in_account['pin']:
            # Nhập mã PIN mới
            new_pin = self.show_input_popup(
            title="Change PIN" if self.language == "English" else "Đổi mã PIN", 
            message="Enter new PIN:" if self.language == "English" else "Nhập mã PIN mới:", show="*"
            )
            # Lưu mã PIN mới
            if not new_pin or create_md5(new_pin) == create_md5(old_pin):
                self.show_custom_error("Change PIN Failed" if self.language == "English" else "Đổi mã PIN thất bại", 
                                       "Invalid old PIN." if self.language == "English" else "Mã PIN mới không hợp lệ."
                )
            else:
                self.logged_in_account['pin'] = create_md5(new_pin)
                save_accounts(self.accounts)
                self.show_popup("Change PIN" if self.language == "English" else "Đổi mã PIN", 
                                "PIN changed successfully!" if self.language == "English" else "Đổi mã PIN thành công!"
                )
        else:
            self.show_custom_error("Change PIN Failed" if self.language == "English" else "Đổi mã PIN thất bại", 
                                   "Incorrect old PIN." if self.language == "English" else "Mã PIN cũ không chính xác."
            )
            

    def create_scrollable_frame(self, parent, bg="#f0f0f0"):
    
    # Tạo container cho canvas và scrollbar
        container = tk.Frame(parent, bg=bg)
        container.pack(fill="both", expand=True)

    # Canvas chính
        canvas = tk.Canvas(container, bg=bg, highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)

    # Scrollbar dọc
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")

    # Kết nối canvas với scrollbar
        canvas.configure(yscrollcommand=scrollbar.set)

    # Tạo frame cuộn bên trong canvas
        scrollable_frame = tk.Frame(canvas, bg=bg)
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    # Hàm cập nhật vùng cuộn
        def update_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

    # Ràng buộc sự kiện thay đổi kích thước của frame
        scrollable_frame.bind("<Configure>", update_scroll_region)

        return canvas, scrollable_frame
    def view_account_list(self):
    # Tạo danh sách tài khoản dưới dạng chuỗi
        account_list = "\n\n".join([f"ID: {id}, Name: {acc['name']}, Balance: {acc['balance']} VND" for id, acc in self.accounts.items()])
    
    # Tạo cửa sổ popup
        popup = tk.Toplevel(self.root)
        popup.title("Account List" if self.language == "English" else "Danh sách tài khoản")
        popup.geometry("500x400")
        popup.configure(bg="#f0f0f0")
    
    # Tạo canvas và frame cuộn
        canvas, scrollable_frame = self.create_scrollable_frame(parent=popup)

    # Thêm danh sách tài khoản vào scrollable_frame
        tk.Label(scrollable_frame, text=account_list, font=("Arial", 12), bg="#f0f0f0", justify="left").pack(pady=10, padx=10)

    # Nút đóng cửa sổ
        close_button = tk.Button(
            popup, text="Close" if self.language == "English" else "Đóng", command=popup.destroy,
            font=("Arial", 12), bg="#4CAF50", fg="white", relief="flat", width=15, height=2
        )   
        close_button.pack(pady=10)

    def freeze_account(self):
        account_id = self.show_input_popup("Freeze Account" if self.language == "English" else "Đóng băng tài khoản", "Enter account number to freeze:" if self.language == "English" else "Nhập số tài khoản cần đóng băng:")
        if account_id and account_id in self.accounts:
            self.accounts[account_id]['is_frozen'] = True
            save_accounts(self.accounts)
            self.show_popup("Freeze Account" if self.language == "English" else "Đóng băng tài khoản", f"Account {account_id} has been frozen." if self.language == "English" else f"Tài khoản {account_id} đã bị đóng băng.")
        else:
            self.show_custom_error("Freeze Account Failed" if self.language == "English" else "Đóng băng thất bại", "Invalid account number." if self.language == "English" else "Số tài khoản không hợp lệ.")

    def unfreeze_account(self):
        account_id = self.show_input_popup("Unfreeze Account" if self.language == "English" else "Mở khóa tài khoản", "Enter account number to unfreeze:" if self.language == "English" else "Nhập số tài khoản cần mở khóa:")
        if account_id and account_id in self.accounts:
            self.accounts[account_id]['is_frozen'] = False
            save_accounts(self.accounts)
            self.show_popup("Unfreeze Account" if self.language == "English" else "Mở khóa tài khoản", f"Account {account_id} has been unfrozen." if self.language == "English" else f"Tài khoản {account_id} đã được mở khóa.")
        else:
            self.show_custom_error("Unfreeze Account Failed" if self.language == "English" else "Mở khóa thất bại", "Invalid account number." if self.language == "English" else "Số tài khoản không hợp lệ.")

    def view_transaction_history(self):
    # Ẩn menu quản trị viên hiện tại
        self.admin_menu_frame.pack_forget()

    # Tạo frame mới cho lịch sử giao dịch
        self.transaction_history_frame = tk.Frame(self.root)
        self.transaction_history_frame.pack()

    # Thêm background vào frame
        canvas = self.add_background(self.transaction_history_frame)
        canvas.create_text(
            300, 110,
            text="Select Transaction Type" if self.language == "English" else "Chọn loại giao dịch",
            font=("Arial", 18, "bold")
        )

    # Các nút chức năng người dùng
        button_style = {
            "font": ("Arial", 14),
            "bg": "#4CAF50",  # Màu nền nút
            "fg": "white",  # Màu chữ
            "relief": "groove",
            "width": 20,
            "height": 2
        }

    # Danh sách các nút và chức năng
        buttons = [
            ("View Deposits" if self.language == "English" else "Xem nạp tiền", self.view_deposit_history, (100, 230)),
            ("View Withdrawals" if self.language == "English" else "Xem rút tiền", self.view_withdraw_history, (490, 230)),
            ("View Transfers" if self.language == "English" else "Xem chuyển tiền", self.view_transfer_history, (490, 320)),
            ("Back" if self.language == "English" else "Quay lại", self.show_admin_menu, (490, 410))
        ]

    # Tạo các nút và đặt ở các tọa độ cụ thể
        for text, command, position in buttons:
            button = tk.Button(self.transaction_history_frame, text=text, command=command, **button_style)
            canvas.create_window(position[0], position[1], window=button)


    def view_deposit_history(self):
        self.show_transaction_details('Nạp tiền', 'Deposit')

    def view_withdraw_history(self):
        self.show_transaction_details('Rút tiền', 'Withdraw')

    def view_transfer_history(self):
        self.show_transaction_details('Chuyển đến', 'Transfer In', 'Transfer Out')

    def show_transaction_details(self, *transaction_types):
        try:
            with open('transaction_history.txt', 'r', encoding='utf-8') as file:
                history_lines = file.readlines()
                filtered_history = [line for line in history_lines if any(transaction_type in line for transaction_type in transaction_types)]
                history = ''.join(filtered_history)
                total_amount = sum(float(line.split(',')[3].split()[0]) for line in filtered_history)

            # Tạo cửa sổ Toplevel để hiển thị lịch sử giao dịch
                popup = tk.Toplevel(self.root)
                popup.title("Transaction History" if self.language == "English" else "Lịch sử giao dịch")
                popup.geometry("600x400")

            # Tạo scrollable frame trong cửa sổ Toplevel
                canvas, scrollable_frame = self.create_scrollable_frame(popup)

            # Hiển thị giao dịch hoặc thông báo không có giao dịch trong frame cuộn
                if history:
                # Hiển thị các dòng lịch sử giao dịch trong scrollable_frame
                    for line in filtered_history:
                        label = tk.Label(scrollable_frame, text=line, font=("Arial", 12), bg="#f0f0f0", anchor="w")
                        label.pack(fill="x", pady=2)

                # Hiển thị tổng số tiền
                    total_label = tk.Label(
                        scrollable_frame,
                        text=f"Total Amount: {total_amount:,} VND" if self.language == "English" else f"Tổng số tiền: {total_amount:,} VND",
                        font=("Arial", 14, "bold"),
                        bg="#f0f0f0",
                        anchor="w"
                    )
                    total_label.pack(fill="x", pady=10)
                else:
                    # Thông báo khi không có giao dịch
                    no_history_label = tk.Label(
                        scrollable_frame,
                        text="No transaction history available." if self.language == "English" else "Không có lịch sử giao dịch.",
                        font=("Arial", 14),
                        bg="#f0f0f0",
                        anchor="w"
                    )
                    no_history_label.pack(fill="x", pady=20)
                close_button = tk.Button(
                            popup, text="Close" if self.language == "English" else "Đóng", command=popup.destroy,
                            font=("Arial", 12), bg="#4CAF50", fg="white", relief="flat", width=15, height=2
                    )   
                close_button.pack(pady=10)

        except FileNotFoundError:
        # Xử lý lỗi nếu không tìm thấy tệp lịch sử giao dịch
            self.show_custom_error(
                "Error" if self.language == "English" else "Lỗi",
                "Transaction history not found." if self.language == "English" else "Không tìm thấy lịch sử giao dịch."
            )

    def log_transaction(self, account_id, transaction_type, amount):
        if self.language == 'English':
            with open('transaction_history.txt', 'a', encoding='utf-8') as file:
                file.write(f"{datetime.datetime.now()}, {account_id}, {transaction_type}, {amount} VND\n")
        else:
            with open('lsu_gd.txt', 'a', encoding='utf-8') as file:
                file.write(f"{datetime.datetime.now()}, {account_id}, {transaction_type}, {amount} VND\n")

    def logout(self):
        if hasattr(self, 'user_menu_frame'):
            self.user_menu_frame.pack_forget()
        if hasattr(self, 'admin_menu_frame'):
            self.admin_menu_frame.pack_forget()
        self.logged_in_account = None
        self.show_account_type_selection()
 
if __name__ == "__main__":
    root = tk.Tk()
    app = ATMApp(root)
    root.mainloop()
