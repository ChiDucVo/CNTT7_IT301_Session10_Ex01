"""Nghiệp vụ soạn tin nhắn có hoàn tác, làm lại trên ứng dụng Zalo.

Tin nhắn nháp là list các từ. Mỗi thao tác ("gõ", từ) hoặc ("xóa", từ) được đẩy vào ngăn xếp hoàn tác;
hoàn tác chuyển thao tác sang ngăn xếp làm lại. Ngăn xếp cài bằng list (ArrayStack), thêm, lấy ở cuối list.
"""


class ArrayStack:
    """Ngăn xếp cài bằng list _items: đỉnh là phần tử cuối list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        """Đặt value lên đỉnh."""
        self._items.append(value)

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        """Trả về phần tử ở đỉnh, không lấy ra; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        """True nếu ngăn xếp không có phần tử."""
        return len(self._items) == 0

    def size(self):
        """Số phần tử."""
        return len(self._items)


class Draft:
    """Có sẵn. Tin nhắn nháp: words, ngăn xếp hoàn tác undo_stack, ngăn xếp làm lại redo_stack."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        """Có sẵn. Nội dung tin nhắn, "(trống)" nếu chưa có từ nào."""
        return " ".join(self.words) if self.words else "(trống)"


def type_word(draft, text):
    """Gõ thêm một từ vào cuối và ghi lại thao tác."""
    word = text.strip()
    # Kiểm tra trước khi thay đổi tin nhắn hoặc lịch sử.
    if not 1 <= len(word) <= 20 or any(char.isspace() for char in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")
    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))
    # Thao tác mới hợp lệ làm mất lịch sử làm lại.
    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()
    return word


def delete_word(draft):
    """Xóa từ cuối và lưu từ bị xóa để có thể hoàn tác."""
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")
    word = draft.words.pop()
    draft.undo_stack.push(("xóa", word))
    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()
    return word


def undo(draft):
    """Đảo ngược thao tác gần nhất và chuyển sang ngăn xếp làm lại."""
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")
    action = draft.undo_stack.pop()
    action_type, word = action
    if action_type == "gõ":
        draft.words.pop()
    else:
        draft.words.append(word)
    draft.redo_stack.push(action)
    return action


def redo(draft):
    """Thực hiện lại thao tác vừa hoàn tác."""
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")
    action = draft.redo_stack.pop()
    action_type, word = action
    if action_type == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()
    draft.undo_stack.push(action)
    return action
