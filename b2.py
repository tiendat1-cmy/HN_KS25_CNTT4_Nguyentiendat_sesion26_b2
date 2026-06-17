#  # Lớp cha: Khuôn mẫu Tướng (Nhưng không dùng thư viện ABC)
# class Hero:
#     def use_ultimate(self):
#         # Ném ra lỗi nếu lớp con quên ghi đè hàm này
#         raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")

# # Lớp con 1: Pháp Sư (Code đúng)
# class Mage(Hero):
#     def use_ultimate(self):
#         print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# # Lớp con 2: Sát Thủ (Lỗi thiết kế)
# class Assassin(Hero):
#     # Lập trình viên quên ghi đè use_ultimate(), tự chế ra hàm mới
#     def stealth_kill(self):
#         print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# # --- KỊCH BẢN LỖI RUNTIME ---
# print("--- LOADING TRẬN ĐẤU ---")
# # Việc khởi tạo Sát Thủ diễn ra trót lọt, không hề có cảnh báo nào!
# team_heroes = [Mage(), Assassin()] 
# print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

# print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# # Vòng lặp Đa hình (Polymorphism)
# for hero in team_heroes:
#     hero.use_ultimate()

# (1) Phân tích lỗi (Code Review) Hãy trả lời các câu hỏi sau:

# Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism) trong Python như thế nào?
# Biến hero có thể tham chiếu tới nhiều kiểu đối tượng khác nhau:MageAssassinhoặc các lớp Hero khác trong tương lai.
# Với đoạn code cũ (không dùng thư viện abc), đối tượng Assassin vẫn được tạo ra thành công và đưa vào mảng trận đấu. Game chỉ văng lỗi NotImplementedError vào đúng khoảnh khắc nào? Tại sao việc báo lỗi muộn như vậy lại là thảm họa đối với trải nghiệm người chơi?
# Lỗi chỉ xảy ra khi vòng lặp chạy tới:
# Khi bạn import và sử dụng module abc (Abstract Base Classes) kèm decorator @abstractmethod cho lớp Hero, nếu lớp Assassin vẫn ngoan cố không ghi đè hàm use_ultimate(), thì lỗi sẽ văng ra vào thời điểm nào? (Lúc loading ván đấu hay lúc giao tranh?).
# Trận đấu bị gián đoạn.Mất dữ liệu trậnTrải nghiệm người chơi rất tệ.Lỗi chỉ được phát hiện khi tính năng được sử dụng.
# Nguyên lý Fail Fast (Thất bại nhanh/Báo lỗi sớm) được thể hiện như thế nào khi chúng ta áp dụng Abstract Base Classes vào kiến trúc Game?
# Ưu điểm:

# Developer phát hiện bug sớm.
# Không đưa dữ liệu sai vào hệ thống.
# Không làm hỏng trận đấu của người chơi.
# Dễ debug hơn rất nhiều.

# ABC đóng vai trò như một "hợp đồng" (Contract):

# Mọi Hero bắt buộc phải có use_ultimate().

# sửa code
from abc import ABC, abstractmethod
# Lớp cha trừu tượng
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass
# Lớp Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")
# Lớp Sát Thủ
class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN AUTO-BATTLE ---
print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [
    Mage(),
    Assassin()
]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")
print("--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()