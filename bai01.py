'''
(1) Phân tích lỗi (Code Review)
Vi phạm tính chất cốt lõi nào?

Tính đóng gói (Encapsulation).

Cơ chế Name Mangling trong Python:

Đổi thành __total_amount (thêm hai dấu gạch dưới __ vào phía trước).

Decorator để xem dữ liệu (Chỉ đọc):

@property.

Hành động của Python tại dòng lệnh self.vat_rate = new_rate:

Tạo ra một thuộc tính Instance mới có tên là vat_rate nằm riêng bên trong đối tượng order_table1, che lấp (shadowing) biến Class vat_rate chung.

Cấu trúc lại hàm cập nhật thuế:

Dùng decorator @classmethod và thay tham số self bằng cls.

(2) Sửa lỗi (Refactoring)
'''
class CoffeeOrder:
    _vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  

    @property
    def total_amount(self):
        return self.__total_amount

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder._vat_rate)

    @property
    def vat_rate(self):
        return CoffeeOrder._vat_rate

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls._vat_rate = new_rate


order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

try:
    order_table1.total_amount = 0
except AttributeError:
    pass

CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")