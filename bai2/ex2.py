# # # Vòng lặp thể hiện tính Đa hình (Polymorphism) như thế nào?
# # # Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính đa hình bằng cách cho phép hệ thống gửi cùng một thông điệp (use_ultimate()) đến các đối tượng thuộc các lớp khác nhau (Mage, Assassin).
# # #
# # # Hệ thống quản lý không cần quan tâm class thực tế của từng đối tượng là gì, mà chỉ cần biết chúng đều là Hero. Tại thời điểm chạy (Runtime), mỗi đối tượng sẽ tự động kích hoạt hành vi tương ứng đã được định nghĩa riêng của lớp đó (Pháp sư tung Mưa Sao Băng, Sát thủ thực hiện Ám Sát).
# # #
# # # Thời điểm văng lỗi ở code cũ và Thảm họa trải nghiệm người chơi?
# #
# # # Thời điểm văng lỗi: Game chỉ phát nổ lỗi NotImplementedError vào đúng khoảnh khắc vòng lặp duyệt tới đối tượng Assassin và gọi phương thức use_ultimate() khi giao tranh tổng bắt đầu.
# #
# # # Thảm họa trải nghiệm: Việc báo lỗi muộn này là một thảm họa vì người chơi đã mất thời gian tìm trận, chọn tướng, và đợi tải trận đấu (Loading). Khi trận đấu đang diễn ra gay cấn, game đột ngột bị sập (Crash). Điều này gây ức chế cực lớn, làm mất điểm xếp hạng của game thủ và trực tiếp hủy hoại uy tín của nhà phát hành game.
# #
# # Dùng module abc, lỗi sẽ văng ra vào thời điểm nào nếu ngoan cố không ghi đè?
# # Thời điểm văng lỗi: Lỗi sẽ văng ra ngay tại thời điểm khởi tạo đối tượng (Assassin()), nghĩa là ngay ở bước Loading trận đấu (dòng lệnh team_heroes = [Mage(), Assassin()]).
# #
# # Python sẽ ngăn chặn hoàn toàn việc tạo ra thực thể của một lớp trừu tượng chưa hoàn thiện và ném ra lỗi TypeError: Can't instantiate abstract class....
#
# Nguyên lý Fail Fast thể hiện như thế nào khi áp dụng ABC vào Game?
# Nguyên lý Fail Fast nghĩa là hệ thống phải báo lỗi ngay lập tức khi phát hiện sai sót, càng sớm càng tốt, trước khi lỗi đó kịp lan rộng và gây ra hậu quả nghiêm trọng hơn.
#
# Khi áp dụng ABC, lỗi thiết kế (quên ghi đè hàm bắt buộc) bị chặn đứng ngay từ lúc khởi tạo đối tượng ở giai đoạn nạp dữ liệu. Việc này giúp đội ngũ kiểm thử (QA/Tester) hoặc hệ thống tự động phát hiện lỗi ngay trong môi trường phát triển (Development) thay vì để lỗi lọt ra ngoài môi trường Runtime của người chơi.

from abc import ABC, abstractmethod


class Hero(ABC):

    @abstractmethod
    def use_ultimate(self):
        pass


class Mage(Hero):

    def use_ultimate(self):
        print(" Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):

    def use_ultimate(self):
        print("🗡 Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


if __name__ == "__main__":
    print("--- LOADING TRẬN ĐẤU ---")

    team_heroes = [Mage(), Assassin()]
    print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

    print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

    for hero in team_heroes:
        hero.use_ultimate()