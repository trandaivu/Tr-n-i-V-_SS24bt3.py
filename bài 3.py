# Vì đây là quy định chung áp dụng cho tất cả thẻ thành viên.Class Attribute giúp chỉ cần cập nhật một lần, toàn bộ thẻ sử dụng tỷ giá mới ngay lập tức.
# Nó không sử dụng:self,dữ liệu của đối tượng,dữ liệu của class
# Do đó đây là một hàm tiện ích (utility function).
# Giúp:tránh gian lận điểm thưởng,tránh dữ liệu âm,đảm bảo tính toàn vẹn dữ liệu
class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return (
            len(card_id) == 4
            and card_id.startswith("RC")
            and card_id[2:].isdigit()
        )

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        old_tier = self.__tier

        self.__points += earned

        if self.__points >= 100:
            self.__tier = "VIP"

        promoted = (
            old_tier == "Standard"
            and self.__tier == "VIP"
        )

        return earned, promoted

    def redeem_points(self, points_to_use):
        if (
            points_to_use <= 0
            or points_to_use > self.__points
        ):
            return None

        self.__points -= points_to_use

        discount = (
            points_to_use
            * MemberCard.point_value_vnd
        )

        return discount


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

cards_database[0]._MemberCard__points = 150
cards_database[0]._MemberCard__tier = "VIP"

cards_database[1]._MemberCard__points = 20


def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


while True:

    choice = input('''
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình
================================================
Chọn chức năng (1-6): ''')

    match choice:
        case "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

            if not cards_database:
                print("Chưa có thẻ thành viên nào.")
                continue

            for index, card in enumerate(cards_database, start=1):
                print(f"{index}. Mã: {card.card_id} | Tên: {card.name:<20} | Điểm: {card.points:<5} | Hạng: {card.tier}")

        case "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

            card_id = input("Nhập mã thẻ: ").strip()

            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ!")
                print("Định dạng đúng: RC01 - RC99")
                continue

            if find_card(card_id):
                print("\nMã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue

            name = input("Nhập tên khách hàng: ").strip()

            card = MemberCard(card_id, name)
            cards_database.append(card)

            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {card.card_id}")
            print(f"Tên khách hàng: {card.name}")
            print(f"Điểm ban đầu: {card.points}")
            print(f"Hạng thẻ: {card.tier}")

        case "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

            card_id = input("Nhập mã thẻ: ").strip()

            card = find_card(card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

            earned, promoted = card.earn_points(bill_amount)

            print(f"\nKhách hàng: {card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {card.points}")

            if promoted:
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

            print(f"Hạng thẻ hiện tại: {card.tier}")

        case "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

            card_id = input("Nhập mã thẻ: ").strip()

            card = find_card(card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))

            discount = card.redeem_points(points_to_use)

            if discount is None:
                print("\nKhông thể đổi điểm!")

                if points_to_use <= 0:
                    print("Số điểm sử dụng phải lớn hơn 0.")
                else:
                    print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")

                print(f"Điểm hiện tại của khách: {card.points}")
                print("Điểm cũ được giữ nguyên:")
                print(f"Số điểm sau giao dịch: {card.points}")
                continue

            print(f"\nĐã trừ {points_to_use} điểm.")
            print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
            print(f"Số điểm còn lại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")

        case "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

            new_value = int(
                input("Nhập tỷ giá mới cho 1 điểm: ")
            )

            if MemberCard.update_point_value(new_value):
                print("\nCập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            else:
                print("Tỷ giá không hợp lệ!")

        case "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
        case _:
            print("Vui lòng chọn từ 1 đến 6.")