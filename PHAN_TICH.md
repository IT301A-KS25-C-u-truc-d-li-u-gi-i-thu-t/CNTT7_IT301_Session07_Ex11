Phân tích và thiết kế: sắp xếp lại danh sách phát
1. Input / Output
Mọi mã bài được chuẩn hóa bằng strip().upper(), tên bài bằng strip().
Chức năng	Đầu vào (kiểu dữ liệu)	Trả về khi hợp lệ	Trả về trong các bẫy
add_song(code, title)	Hai chuỗi str	Đã thêm: ZM001 - Bình minh trên phố	Bài ZM001 đã có trong danh sách phát.; danh sách rỗng vẫn thêm được
insert_after(after_code, code, title)	Ba chuỗi str	Đã chèn: ZM004 - Phố cũ (sau ZM001)	Bài ZM004 đã có trong danh sách phát. hoặc Không tìm thấy bài ZM999 để chèn sau.; ưu tiên kiểm tra trùng; chèn sau cuối phải cập nhật tail
move_to_top(code)	Chuỗi str	Đã đưa lên đầu: ZM002 - Mưa đêm	Bài ZM001 đã ở đầu danh sách phát. hoặc Không tìm thấy bài ZM999 trong danh sách phát.; chuyển bài cuối phải cập nhật tail
to_lines()	Không có tham số ngoài self	list[str] chứa các dòng đánh số từ 1	["Danh sách phát đang trống."] nếu rỗng


2. Giải pháp
insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự
Ví dụ chèn X sau A:
Trước: head -> A -> B -> C -> None
                         tail = C
Node mới: X -> None
Gán đúng thứ tự:
1. node.next = current.next: X trỏ đến B, giữ phần sau.
2. current.next = node: A trỏ đến X.
head -> A -> X -> B -> C -> None
                       tail = C
Nếu gán ngược mà không lưu liên kết cũ:
current.next = node:      A -> X -> None     B -> C -> None (bị tách)
node.next = current.next: A -> X --+
                               ^---+ (X trỏ chính nó)
Danh sách mất đường dẫn tới B, C và tạo vòng lặp tại X. Nếu chèn sau tail, cập nhật tail = node. Tăng size đúng một lần.
move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp
Cần giữ prev (node trước) và current (node cần chuyển) để gỡ node mà không mất phần sau.

Bài ở giữa: chuyển B lên đầu.
Trước: head -> A -> B -> C -> None
              prev current  tail
Gỡ:    head -> A ------> C -> None
                   B -> C
Sau:   head -> B -> A -> C -> None
                        tail = C
Gán prev.next = current.next, current.next = self.head, self.head = current. Tail không đổi.

Bài ở cuối: chuyển C lên đầu.
Trước: head -> A -> B -> C -> None
                   prev current/tail
Gỡ:    head -> A -> B -> None     C -> None
                   tail mới
Sau:   head -> C -> A -> B -> None
                        tail = B
Gán prev.next = current.next (None), self.tail = prev, current.next = self.head, self.head = current. Không tạo node mới, size không đổi. Nếu current là head thì không sửa liên kết.
3. Mã giả
insert_after
Chuẩn hóa after_code, code, title
Nếu code đã có trong tập mã: trả thông báo trùng
Tìm current theo after_code
Nếu không tìm thấy: trả thông báo lỗi
Tạo node mới chứa code và title
node.next = current.next
current.next = node
Nếu current là tail: tail = node
size = size + 1
Thêm code vào tập mã
Trả thông báo chèn thành công
move_to_top
Chuẩn hóa code
prev = None
current = head
Trong khi current khác None:
    Nếu mã của current bằng code: dừng duyệt
    prev = current
    current = current.next
Nếu current là None: trả thông báo không tìm thấy
Nếu current là head: trả thông báo đã ở đầu
prev.next = current.next
Nếu current là tail: tail = prev
current.next = head
head = current
Trả thông báo thành công
4. Big-O thời gian (n là số bài)
Chức năng	Big-O	Lý do
add_song	O(1) trung bình, khấu hao	Kiểm tra trùng bằng set và nối trực tiếp qua tail
insert_after	O(n)	Tìm bài mốc O(n), sửa liên kết O(1), cập nhật set O(1) trung bình
move_to_top	O(n)	Duyệt tìm bài và node trước nó
to_lines	O(n)	Duyệt từng node và tạo dòng hiển thị


Trong move_to_top: phần tìm tốn O(n) trong trường hợp xấu nhất, phần gỡ và nối tốn O(1). Không thay đổi size hay tập mã.

So với list Python: chèn giữa hoặc đưa bài lên đầu phải dịch chuyển các tham chiếu phần tử, tốn O(n). Danh sách liên kết chỉ sửa một số liên kết, O(1) khi đã biết node và node trước; tìm theo mã vẫn O(n).

Tập mã phụ trợ dùng O(n) bộ nhớ để kiểm tra trùng. Thao tác set có thể tốn O(n) trong trường hợp xấu nhất; O(1) là chi phí trung bình/khấu hao. Nếu không dùng set, add_song phải duyệt kiểm tra trùng O(n). Các phân tích trên giả sử độ dài mã và tên bài bị giới hạn. to_lines cần O(n) bộ nhớ cho kết quả.