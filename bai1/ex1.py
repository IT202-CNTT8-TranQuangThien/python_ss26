# Tại sao dòng print(f"Chiến binh {w1.name}...") văng lỗi AttributeError?
# # Nguyên nhân: Lập trình viên mới đã định nghĩa hàm __init__ ở lớp con Warrior nhưng quên không gọi hàm khởi tạo của lớp cha (Character).
# #
# # In Python, khi lớp con ghi đè (override) hàm __init__, hàm __init__ của lớp cha sẽ không tự động được gọi. Do đó, các thuộc tính name, hp, attack_power chưa từng được tạo ra cho đối tượng w1.
# #
# # Cú pháp thiếu: Thiếu dòng gọi hàm cha: super().__init__(name, hp, attack_power).

# Cách khác để gọi hàm khởi tạo của Character (không dùng super())?
# Ta có thể gọi trực tiếp thông qua tên lớp cha và truyền thủ công biến self vào làm tham số đầu tiên như sau:
#
# Python
# Character.__init__(self, name, hp, attack_power)

# Câu 3: Lỗi ở dòng if w1 > w2: tên là gì? Tại sao dấu > vô tác dụng?
# Tên lỗi (Exception): TypeError.
#
# Lý do: Python mặc định không biết cách so sánh hai đối tượng do người dùng tự định nghĩa (Custom Object) vì chúng chứa nhiều thuộc tính phức tạp bên trong (máu, giáp, tên...). Python không thể tự quyết định xem nên so sánh theo máu, theo tên hay theo giáp nếu lập trình viên không chỉ định luật rõ ràng.
#
# Câu 4: Cần khai báo "Dunder method" nào để dấu > hoạt động? Nhận mấy tham số?
# Dunder method cần dùng: __gt__ (viết tắt của Greater Than).
#
# Số lượng tham số: Hàm này nhận vào 2 tham số:
#
# self: Đại diện cho đối tượng nằm bên trái dấu > (ví dụ là w1).
#
# other: Đại diện cho đối tượng nằm bên phải dấu > (ví dụ là w2).

class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        if isinstance(other, Warrior):
            return self.get_total_power() > other.get_total_power()
        return NotImplemented


if __name__ == "__main__":
    w1 = Warrior("Arthur", 1000, 150, 50)
    w2 = Warrior("Lancelot", 900, 180, 10)

    print(f"Chiến binh {w1.name} xuất trận!")

    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")