"""Nghiep vu danh sach dat coc truoc dien thoai moi cua CellphoneS."""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sach lien ket don co head va tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Co san. Chuoi dang A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Dem so node bang cach duyet tu head."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def add_last(self, value):
        """Them node moi vao cuoi danh sach."""
        new_node = Node(value)

        # Neu danh sach rong, node moi la ca head va tail.
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Noi node cuoi hien tai voi node moi.
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lay gia tri tai chi so bat dau tu 0."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        current_index = 0

        while current is not None:
            if current_index == index:
                return current.value
            current = current.next
            current_index += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chen node tai chi so index, index=0 la dau danh sach."""
        total = self.count()
        if index < 0 or index > total:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        # Chen vao dau (bao gom truong hop danh sach rong).
        if index == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node
            return

        # Tim node dung ngay truoc vi tri can chen.
        previous = self.head
        current_index = 0
        while current_index < index - 1:
            previous = previous.next
            current_index += 1

        new_node.next = previous.next
        previous.next = new_node

        # Chen vao cuoi thi cap nhat tail.
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xoa node tai chi so index va tra ve gia tri cua node do."""
        total = self.count()
        if index < 0 or index >= total:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Xoa node dau danh sach.
        if index == 0:
            removed = self.head
            self.head = self.head.next

            # Neu vua xoa node duy nhat, tail cung phai rong.
            if self.head is None:
                self.tail = None
            return removed.value

        # Tim node dung ngay truoc node can xoa.
        previous = self.head
        current_index = 0
        while current_index < index - 1:
            previous = previous.next
            current_index += 1

        removed = previous.next
        previous.next = removed.next

        # Neu xoa node cuoi, tail lui ve node truoc no.
        if removed is self.tail:
            self.tail = previous

        return removed.value


def make_list():
    """Co san. Danh sach mau KH101 den KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Chuan hoa va kiem tra ma khach hang."""
    code = text.strip().upper()

    # Ma hop le gom KH va dung 3 chu so.
    if len(code) != 5 or code[:2] != "KH" or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    # Kiem tra trung ma truoc khi kiem tra vi tri.
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách %s đã có trong danh sách" % code)
        current = current.next

    return code


def parse_position(text, largest):
    """Chuyen vi tri nhap vao thanh so nguyen trong khoang cho phep."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError("Vị trí phải từ 1 đến %d" % largest)

    return position


def deposit(customers, text):
    """Nhan coc va them khach vao cuoi danh sach."""
    code = check_code(customers, text)
    position = customers.count() + 1
    customers.add_last(code)
    return code, position


def prioritize(customers, text, position_text):
    """Chen khach uu tien vao vi tri nguoi dung chon."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Huy khach tai vi tri nguoi dung chon."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Lay toi da 3 khach ke tu vi tri bat dau."""
    total = customers.count()
    start = parse_position(start_text, total)

    result = []
    current = customers.head
    current_position = 1

    # Di den node tai vi tri bat dau.
    while current is not None and current_position < start:
        current = current.next
        current_position += 1

    # Lay toi da PAGE_SIZE node, khong vuot qua cuoi danh sach.
    taken = 0
    while current is not None and taken < PAGE_SIZE:
        result.append((current_position, current.value))
        current = current.next
        current_position += 1
        taken += 1

    return result
