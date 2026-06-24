class BankAccount:
    def __init__(self, id, owner_name, bank_name, initial_balance, deposit_amount, withdraw_amount, transaction_fee):
        self.id = id
        self.owner_name = owner_name
        self.bank_name = bank_name
        self.initial_balance = initial_balance
        self.deposit_amount = deposit_amount
        self.withdraw_amount = withdraw_amount
        self.transaction_fee = transaction_fee
        
        self.final_balance = 0
        self.balance_type = ""
        
        self.calculate_final_balance()
        self.classify_balance()

    def calculate_final_balance(self):
        self.final_balance = self.initial_balance + self.deposit_amount - self.withdraw_amount - self.transaction_fee

    def classify_balance(self):
        if self.final_balance < 0:
            self.balance_type = "Âm"
        elif self.final_balance < 5000000:
            self.balance_type = "Thấp"
        elif self.final_balance < 50000000:
            self.balance_type = "Trung bình"
        else:
            self.balance_type = "Cao"

class BankAccountManager:
    def __init__(self):
        self.accounts = []

    def add_account(self, acc):
        self.accounts.append(acc)

    def show_all(self):
        if not self.accounts:
            print("Danh sách tài khoản đang rỗng!")
            return
        print(f"{'Mã':<10} {'Tên':<15} {'Ngân hàng':<15} {'Số dư đầu':<12} {'Nạp':<10} {'Rút':<10} {'Phí':<10} {'Số dư cuối':<12} {'Loại':<10}")
        for acc in self.accounts:
            print(f"{acc.id:<10} {acc.owner_name:<15} {acc.bank_name:<15} {acc.initial_balance:<12} {acc.deposit_amount:<10} {acc.withdraw_amount:<10} {acc.transaction_fee:<10} {acc.final_balance:<12} {acc.balance_type:<10}")

    def update_account(self, id, init, dep, withd, fee):
        acc = self.search_account_by_id(id)
        if acc:
            acc.initial_balance = init
            acc.deposit_amount = dep
            acc.withdraw_amount = withd
            acc.transaction_fee = fee
            acc.calculate_final_balance()
            acc.classify_balance()
            return True
        return False

    def delete_account(self, id):
        acc = self.search_account_by_id(id)
        if acc:
            self.accounts.remove(acc)
            return True
        return False

    def search_account(self, keyword):
        results = [acc for acc in self.accounts if keyword.lower() in acc.owner_name.lower() or keyword.lower() in acc.bank_name.lower()]
        return results

    def search_account_by_id(self, id):
        for acc in self.accounts:
            if acc.id == id:
                return acc
        return None

def get_valid_number(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val < 0:
                print("Giá trị không được âm!")
                continue
            return val
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

def main():
    manager = BankAccountManager()
    while True:
        print("\n================ MENU ================")
        print("1. Hiển thị danh sách tài khoản")
        print("2. Thêm tài khoản mới")
        print("3. Cập nhật tài khoản")
        print("4. Xóa tài khoản")
        print("5. Tìm kiếm tài khoản")
        print("6. Thoát")
        choice = input("Nhập lựa chọn của bạn: ")

        if choice == "1":
            manager.show_all()
        
        elif choice == "2":
            id = input("Mã tài khoản: ")
            if not id.strip(): print("Mã không được rỗng!"); continue
            if manager.search_account_by_id(id): print("Mã tài khoản đã trùng!"); continue
            
            owner = input("Tên chủ tài khoản: ")
            bank = input("Tên ngân hàng: ")
            if not owner.strip() or not bank.strip(): print("Tên không được để trống!"); continue
            
            init = get_valid_number("Số dư ban đầu: ")
            dep = get_valid_number("Số tiền nạp: ")
            withd = get_valid_number("Số tiền rút: ")
            fee = get_valid_number("Phí giao dịch: ")
            
            acc = BankAccount(id, owner, bank, init, dep, withd, fee)
            manager.add_account(acc)
            print("Thêm tài khoản thành công!")

        elif choice == "3":
            id = input("Mã tài khoản cần cập nhật: ")
            if not manager.search_account_by_id(id):
                print("Không tìm thấy tài khoản cần cập nhật!")
            else:
                init = get_valid_number("Số dư ban đầu mới: ")
                dep = get_valid_number("Số tiền nạp mới: ")
                withd = get_valid_number("Số tiền rút mới: ")
                fee = get_valid_number("Phí giao dịch mới: ")
                manager.update_account(id, init, dep, withd, fee)
                print("Cập nhật tài khoản thành công!")

        elif choice == "4":
            id = input("Mã tài khoản cần xóa: ")
            if not manager.search_account_by_id(id):
                print("Không tìm thấy tài khoản cần xóa!")
            else:
                confirm = input("Bạn có chắc muốn xóa không? (Y/N): ")
                if confirm.lower() == 'y':
                    manager.delete_account(id)
                    print("Xóa tài khoản thành công!")
                elif confirm.lower() == 'n':
                    print("Đã hủy thao tác.")
                else:
                    print("Lựa chọn không hợp lệ!")

        elif choice == "5":
            key = input("Nhập từ khóa tìm kiếm: ")
            found = manager.search_account(key)
            if not found:
                print("Không tìm thấy tài khoản phù hợp!")
            else:
                for acc in found:
                    print(f"- {acc.id}: {acc.owner_name} ({acc.bank_name})")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý tài khoản ngân hàng!")
            break
        else:
            print("Nhập sai lựa chọn menu!")

if __name__ == "__main__":
    main()