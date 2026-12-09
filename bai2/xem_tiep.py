# xem_tiep.py
# Danh sach lien ket don cho tinh nang "Xem tiep" cua FPT Play.


class Node:
    """Mot nut trong danh sach lien ket don."""

    def __init__(self, data):
        self.data = data
        self.next = None


def to_text(head):
    """Chuyen danh sach tu head thanh chuoi de hien thi."""
    if head is None:
        return "None"

    result = ""
    current = head

    while current is not None:
        result += str(current.data) + " -> "
        current = current.next

    return result + "None"


def make_list():
    """Tao danh sach mau gom 4 chuong trinh."""
    first = Node("Cà phê sáng")
    second = Node("V-League vòng 5")
    third = Node("Thời sự 19h")
    fourth = Node("Phim tối thứ Bảy")

    first.next = second
    second.next = third
    third.next = fourth

    return first


class ContinueList:
    """Quan ly danh sach xem tiep bang head va tail."""

    def __init__(self, head=None):
        self.head = head
        self.tail = None
        self.size = 0

        # Tim tail va dem so nut cua danh sach ban dau.
        current = self.head
        while current is not None:
            self.tail = current
            self.size += 1
            current = current.next

    def is_empty(self):
        return self.head is None

    def to_text(self):
        return to_text(self.head)

    def count(self):
        return self.size

    def find(self, name):
        """Tim nut co ten chuong trinh."""
        current = self.head
        while current is not None:
            if current.data == name:
                return current
            current = current.next
        return None

    def add_first(self, name):
        """Them mot nut vao dau danh sach."""
        new_node = Node(name)

        if self.head is None:
            # Danh sach rong: head va tail cung tro den nut moi.
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self.size += 1

    def remove(self, name):
        """Xoa chuong trinh theo ten. Tra ve True neu xoa thanh cong."""
        if self.head is None:
            return False

        # Truong hop can xoa nut dau.
        if self.head.data == name:
            removed = self.head
            self.head = self.head.next
            removed.next = None
            self.size -= 1

            if self.head is None:
                # Xoa nut duy nhat: ca head va tail deu phai rong.
                self.tail = None
            return True

        previous = self.head
        current = self.head.next

        while current is not None:
            if current.data == name:
                previous.next = current.next

                # Neu xoa tail, tail lui ve nut dung truoc.
                if current == self.tail:
                    self.tail = previous

                current.next = None
                self.size -= 1
                return True

            previous = current
            current = current.next

        return False

    def watch(self, name):
        """Mo chuong trinh: dua len dau, khong tao nut trung lap."""
        if name is None or name == "":
            return False

        # Neu da o dau thi khong can thay doi danh sach.
        if self.head is not None and self.head.data == name:
            return True

        # Tim va go nut cu neu chuong trinh da ton tai.
        if self.find(name) is not None:
            self.remove(name)

        # Them chuong trinh vua mo vao dau.
        self.add_first(name)

        # Chi giu toi da 5 chuong trinh.
        if self.size > 5:
            oldest_name = self.tail.data
            self.remove(oldest_name)
            return oldest_name

        return True

    def next_to_watch(self):
        """Tra ve ten chuong trinh o dau; None neu danh sach rong."""
        if self.head is None:
            return None
        return self.head.data

    def mark_watched(self, name=None):
        """Danh dau da xem xong. Neu khong truyen ten, xoa nut dau."""
        if self.head is None:
            return False

        if name is None:
            name = self.head.data

        return self.remove(name)
