"""Chỉnh sửa thứ tự danh sách phát Zing MP3."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.song_codes = set()

    # Tìm node theo mã bài hát
    def find(self, code):
        current = self.head

        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                return current

            current = current.next

        return None

    # Thêm bài vào cuối
    def add_song(self, code, title):
        code = code.strip().upper()
        title = title.strip()

        if code in self.song_codes:
            return f"Bài {code} đã có trong danh sách phát."

        node = Node(f"{code} - {title}")

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1
        self.song_codes.add(code)

        return f"Đã thêm: {node.value}"

    # Chèn bài mới sau bài mốc
    def insert_after(self, after_code, code, title):
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()

        # Kiểm tra trùng trước khi tìm bài mốc
        if code in self.song_codes:
            return f"Bài {code} đã có trong danh sách phát."

        current = self.find(after_code)

        if current is None:
            return f"Không tìm thấy bài {after_code} để chèn sau."

        node = Node(f"{code} - {title}")

        # Nối node mới với phần sau trước
        node.next = current.next

        # Nối bài mốc với node mới
        current.next = node

        # Cập nhật tail nếu chèn sau bài cuối
        if current is self.tail:
            self.tail = node

        self.size += 1
        self.song_codes.add(code)

        return f"Đã chèn: {node.value} (sau {after_code})"

    # Đưa một bài lên đầu danh sách
    def move_to_top(self, code):
        code = code.strip().upper()

        current = self.head
        prev = None

        # Tìm bài cần chuyển và node đứng trước
        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                break

            prev = current
            current = current.next

        # Không tìm thấy bài
        if current is None:
            return f"Không tìm thấy bài {code} trong danh sách phát."

        # Bài đã ở đầu
        if current is self.head:
            return f"Bài {code} đã ở đầu danh sách phát."

        # Gỡ node khỏi vị trí hiện tại
        prev.next = current.next

        # Nếu gỡ node cuối thì cập nhật tail
        if current is self.tail:
            self.tail = prev

        # Nối chính node đó vào đầu danh sách
        current.next = self.head
        self.head = current

        return f"Đã đưa lên đầu: {current.value}"

    # Hiển thị danh sách phát
    def to_lines(self):
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head
        position = 1

        while current is not None:
            lines.append(f"{position}. {current.value}")

            current = current.next
            position += 1

        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()

    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))

    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))

    print(playlist.add_song("ZM006", "Ngày nắng"))

    for line in playlist.to_lines():
        print(line)

    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))

    print(playlist.add_song("ZM007", "Đêm thành phố"))

    for line in playlist.to_lines():
        print(line)

    print("Số bài:", playlist.size,
        "| bài cuối:", playlist.tail.value)