# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem tin nhắn | Lựa chọn `1` (str) | `Tin nhắn: Chào anh Hùng` (hoặc nội dung hiện tại) | Nếu không còn từ: `Tin nhắn: (trống)` |
| 2. Gõ một từ | `2`, sau đó nhập từ (str) | Ví dụ `Tin nhắn: Chào anh Lan` | `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` nếu từ rỗng, có khoảng trắng bên trong hoặc quá 20 ký tự |
| 3. Xóa từ cuối | `3` | Ví dụ `Đã xóa "Hùng". Tin nhắn: Chào anh` | `Lỗi: Tin nhắn đang trống` nếu không còn từ |
| 4. Hoàn tác | `4` | Ví dụ `Đã hoàn tác (gõ "Lan"). Tin nhắn: Chào anh` | `Lỗi: Không có thao tác để hoàn tác` nếu undo_stack rỗng |
| 5. Làm lại | `5` | Ví dụ `Đã làm lại (xóa "Hùng"). Tin nhắn: Chào anh` | `Lỗi: Không có thao tác để làm lại` nếu redo_stack rỗng, kể cả sau khi gõ/xóa mới hợp lệ |
| 6. Thoát | `6` | `Đã lưu bản nháp. Tạm biệt!` và kết thúc vòng lặp | Không có |
| Menu sai | Ví dụ `x`, `0`, `7`, chuỗi rỗng | Không thực hiện thao tác | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Hàm `type_word` bỏ khoảng trắng hai đầu bằng `strip()` trước khi kiểm tra, đúng theo mô tả hàm khởi đầu. Ví dụ `" Chào "` hợp lệ, còn `"hai từ"`, `""`, `"   "`, từ 21 ký tự hoặc có tab ở giữa đều không hợp lệ. Từ có đúng 1 hoặc 20 ký tự được chấp nhận.

### Dữ liệu và các hàm nghiệp vụ

- `Draft.words`: list các từ đang có trong tin nhắn.
- `Draft.undo_stack`: lịch sử các thao tác đã thực hiện, có thể hoàn tác.
- `Draft.redo_stack`: các thao tác đã hoàn tác, có thể làm lại.
- Mỗi thao tác là tuple `(loại_thao_tác, từ)`, trong đó loại là `"gõ"` hoặc `"xóa"`. Lưu cả từ khi xóa để có thể khôi phục chính xác.
- Hai ngăn xếp dùng list, đỉnh nằm ở cuối. Tuân theo LIFO (vào sau, ra trước).
- `Draft()` khởi tạo rỗng theo lớp có sẵn. `main()` thêm ba từ `Chào`, `anh`, `Hùng` bằng `type_word` để ghi lịch sử và cho phép hoàn tác đến rỗng.

| Hàm | Input | Output / ngoại lệ |
|---|---|---|
| `ArrayStack.push(value)` | Phần tử bất kỳ | Thêm phần tử, trả về `None` |
| `ArrayStack.pop()` | Không | Lấy và trả về phần tử đỉnh; nếu rỗng: `IndexError("ngăn xếp rỗng")` |
| `ArrayStack.peek()` | Không | Trả về phần tử đỉnh mà không lấy ra; nếu rỗng: `IndexError("ngăn xếp rỗng")` |
| `ArrayStack.is_empty()` | Không | `True` nếu rỗng, ngược lại `False` |
| `ArrayStack.size()` | Không | Số phần tử (int) |
| `Draft.text()` | Không | Chuỗi ghép các từ; nếu rỗng trả về `(trống)` |
| `type_word(draft, text)` | Draft, str | Từ hợp lệ sau strip; nếu sai báo `ValueError` với thông báo ở bảng trên (không có tiền tố `Lỗi: `) |
| `delete_word(draft)` | Draft | Từ bị xóa; nếu tin nhắn rỗng báo `ValueError` |
| `undo(draft)` | Draft | Tuple thao tác vừa hoàn tác; nếu lịch sử rỗng báo `ValueError` |
| `redo(draft)` | Draft | Tuple thao tác vừa làm lại; nếu lịch sử rỗng báo `ValueError` |

### Xử lý các bẫy

1. Hoàn tác xóa: lấy thao tác `(xóa, từ)` từ undo_stack, thêm chính từ đó vào cuối words rồi chuyển thao tác sang redo_stack. Ví dụ xóa Hùng rồi hoàn tác sẽ khôi phục Hùng.
2. Thao tác mới: sau khi hoàn tác, gõ hoặc xóa hợp lệ sẽ xóa sạch redo_stack. Làm lại tiếp theo báo lỗi. Thao tác không hợp lệ không thay đổi dữ liệu hoặc lịch sử.
3. Hoàn tác hết: do ba từ ban đầu cũng có lịch sử gõ, hoàn tác đến khi undo_stack rỗng sẽ cho tin nhắn `(trống)`. Hoàn tác tiếp chỉ báo lỗi và giữ nguyên trạng thái.
4. Peek: với stack `[A, B, C]`, gọi peek hai lần đều trả về C, size vẫn là 3. Peek chỉ đọc `_items[-1]`.
5. Nhập sai: kiểm tra trước khi sửa dữ liệu. Menu sai, từ không hợp lệ, xóa khi rỗng hoặc undo/redo khi rỗng không làm dừng CLI. Sau khi báo lỗi, chương trình in lại menu.

## 2. Luồng chương trình

### Mã giả chương trình chính

```text
Tạo draft = Draft()
Với mỗi từ trong [Chào, anh, Hùng]:
    Gọi type_word(draft, từ)
Lặp:
    In menu
    Đọc lựa chọn
    Thử:
        1: In draft.text()
        2: Nhập từ, gọi type_word, in tin nhắn
        3: Gọi delete_word, in từ đã xóa và tin nhắn
        4: Gọi undo, in thao tác hoàn tác và tin nhắn
        5: Gọi redo, in thao tác làm lại và tin nhắn
        6: In lời chào, thoát vòng lặp
        Khác: In thông báo lựa chọn không hợp lệ
    Nếu gặp ValueError hoặc IndexError:
        In "Lỗi: " + thông báo ngoại lệ
    Nếu hết luồng nhập:
        Thoát vòng lặp an toàn
```

### Mã giả các thao tác

```text
GÕ TỪ:
    Bỏ khoảng trắng hai đầu và kiểm tra từ
    Nếu sai: báo lỗi
    Thêm từ vào cuối words
    Push (gõ, từ) vào undo_stack
    Xóa hết redo_stack
    Trả về từ

XÓA TỪ:
    Nếu words rỗng: báo lỗi
    Pop từ cuối words
    Push (xóa, từ) vào undo_stack
    Xóa hết redo_stack
    Trả về từ

UNDO:
    Nếu undo_stack rỗng: báo lỗi
    Pop thao tác từ undo_stack
    Nếu là gõ: bỏ từ cuối words
    Nếu là xóa: thêm lại từ vào cuối words
    Push thao tác sang redo_stack
    Trả về thao tác

REDO:
    Nếu redo_stack rỗng: báo lỗi
    Pop thao tác từ redo_stack
    Nếu là gõ: thêm lại từ vào cuối words
    Nếu là xóa: bỏ từ cuối words
    Push thao tác sang undo_stack
    Trả về thao tác
```

Chỉ `main.py` sử dụng `input()` và `print()`. Các hàm nghiệp vụ trả về giá trị hoặc phát sinh ngoại lệ, không trực tiếp tương tác với người dùng. Redo không gọi `type_word` hoặc `delete_word`, vì các hàm đó sẽ xóa lịch sử redo còn lại.

## 3. Hai ngăn xếp sau từng thao tác

Ký hiệu `G(từ)` là thao tác gõ và `X(từ)` là thao tác xóa. Mỗi list dưới đây là hình biểu diễn một ngăn xếp nằm ngang, đáy bên trái, đỉnh bên phải. `[]` là ngăn xếp rỗng.

```text
ĐÁY  [ thao tác cũ | ... | thao tác mới ]  ĐỈNH
                                  push/pop tại đây
```

Bảng mô phỏng toàn bộ chuỗi thao tác mẫu, kể cả các lựa chọn tiếp theo trong `kiem_tra.py`:

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo Draft | (trống) | `[]` | `[]` |
| Gõ Chào (khởi tạo) | Chào | `[G(Chào)]` | `[]` |
| Gõ anh (khởi tạo) | Chào anh | `[G(Chào), G(anh)]` | `[]` |
| Gõ Hùng (khởi tạo) | Chào anh Hùng | `[G(Chào), G(anh), G(Hùng)]` | `[]` |
| 1. Xem | Chào anh Hùng | `[G(Chào), G(anh), G(Hùng)]` | `[]` |
| 3. Xóa Hùng | Chào anh | `[G(Chào), G(anh), G(Hùng), X(Hùng)]` | `[]` |
| 2. Gõ Lan | Chào anh Lan | `[G(Chào), G(anh), G(Hùng), X(Hùng), G(Lan)]` | `[]` |
| 4. Undo gõ Lan | Chào anh | `[G(Chào), G(anh), G(Hùng), X(Hùng)]` | `[G(Lan)]` |
| 4. Undo xóa Hùng | Chào anh Hùng | `[G(Chào), G(anh), G(Hùng)]` | `[G(Lan), X(Hùng)]` |
| 5. Redo xóa Hùng | Chào anh | `[G(Chào), G(anh), G(Hùng), X(Hùng)]` | `[G(Lan)]` |
| 2. Gõ ơi | Chào anh ơi | `[G(Chào), G(anh), G(Hùng), X(Hùng), G(ơi)]` | `[]` |
| 5. Redo (lỗi) | Chào anh ơi | `[G(Chào), G(anh), G(Hùng), X(Hùng), G(ơi)]` | `[]` |
| 2. Gõ hai từ (lỗi) | Chào anh ơi | `[G(Chào), G(anh), G(Hùng), X(Hùng), G(ơi)]` | `[]` |
| 4. Undo gõ ơi | Chào anh | `[G(Chào), G(anh), G(Hùng), X(Hùng)]` | `[G(ơi)]` |
| 4. Undo xóa Hùng | Chào anh Hùng | `[G(Chào), G(anh), G(Hùng)]` | `[G(ơi), X(Hùng)]` |
| 4. Undo gõ Hùng | Chào anh | `[G(Chào), G(anh)]` | `[G(ơi), X(Hùng), G(Hùng)]` |
| 4. Undo gõ anh | Chào | `[G(Chào)]` | `[G(ơi), X(Hùng), G(Hùng), G(anh)]` |
| 4. Undo gõ Chào | (trống) | `[]` | `[G(ơi), X(Hùng), G(Hùng), G(anh), G(Chào)]` |
| 4. Undo (lỗi) | (trống) | `[]` | `[G(ơi), X(Hùng), G(Hùng), G(anh), G(Chào)]` |
| 5. Redo gõ Chào | Chào | `[G(Chào)]` | `[G(ơi), X(Hùng), G(Hùng), G(anh)]` |
| x. Menu sai | Chào | `[G(Chào)]` | `[G(ơi), X(Hùng), G(Hùng), G(anh)]` |
| 6. Thoát | Chào | `[G(Chào)]` | `[G(ơi), X(Hùng), G(Hùng), G(anh)]` |

Ví dụ hình vẽ đứng tại thời điểm sau khi hoàn tác gõ Lan:

```text
    HOÀN TÁC                 LÀM LẠI
   +----------+
   | X(Hùng)  | <- đỉnh     +----------+
   | G(Hùng)  |             | G(Lan)   | <- đỉnh
   | G(anh)   |             +----------+
   | G(Chào)  |                đáy
   +----------+
       đáy
```

## 4. Đỉnh ở cuối hay ở đầu list

Giả sử ngăn xếp có n phần tử.

| Thao tác | Đỉnh ở cuối list | Đỉnh ở đầu list |
|---|---|---|
| push | `append(value)` — O(1) khấu hao | `insert(0, value)` — O(n) |
| pop | `pop()` — O(1) khấu hao | `pop(0)` — O(n) |
| peek | `_items[-1]` — O(1) | `_items[0]` — O(1) |
| is_empty | O(1) | O(1) |
| size | O(1) | O(1) |

Nếu đỉnh ở đầu list, mỗi lần thêm hoặc xóa phần tử đầu phải dịch chuyển các phần tử còn lại. Nếu đỉnh ở cuối, không phải dịch chuyển toàn bộ list; đôi khi list phải cấp phát lại bộ nhớ nên chi phí push/pop được tính theo khấu hao. Vì vậy đặt đỉnh ở cuối list hiệu quả hơn và phù hợp với LIFO.

- Undo/redo: O(1) khấu hao cho thao tác nghiệp vụ, chưa tính việc ghép chuỗi để hiển thị.
- Gõ từ: O(m + r) với m là độ dài dữ liệu nhập, r là số thao tác redo bị xóa.
- Xóa từ: O(1 + r) khấu hao.
- Hiển thị: O(k) với k là tổng số ký tự và dấu cách của tin nhắn.
- Bộ nhớ: O(n + u + r) phần tử/tham chiếu, với n là số từ, u và r là số thao tác trong hai stack. Từ hợp lệ tối đa 20 ký tự.

## 5. Kiểm thử

Chạy `python kiem_tra.py` trong thư mục bài. Kết quả thực tế:

```text
ĐẠT      | ArrayStack: push, pop, peek, is_empty, size, rỗng
ĐẠT      | gõ từ, xóa từ, dữ liệu sai
ĐẠT      | hoàn tác, làm lại, thao tác mới xóa làm lại
ĐẠT      | chạy thử main.py với các thao tác mẫu
Kết quả: 4/4 mục đạt
```

Chạy `python main.py` để tương tác trực tiếp. Chương trình chỉ quản lý bản nháp trong bộ nhớ; thông báo khi thoát theo yêu cầu đề, không bổ sung cơ chế lưu file vì đề không yêu cầu.
