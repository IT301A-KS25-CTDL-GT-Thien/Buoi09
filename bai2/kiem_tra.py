# kiem_tra.py
# Bo kiem tra don gian cac truong hop quan trong cua bai.

import subprocess
import sys
import unittest

from xem_tiep import ContinueList, Node, make_list


class TestContinueList(unittest.TestCase):

    def test_make_list(self):
        linked = ContinueList(make_list())
        self.assertEqual(linked.count(), 4)
        self.assertEqual(
            linked.to_text(),
            "Cà phê sáng -> V-League vòng 5 -> Thời sự 19h -> Phim tối thứ Bảy -> None"
        )

    def test_move_tail_to_head(self):
        linked = ContinueList(make_list())
        linked.watch("Phim tối thứ Bảy")
        self.assertEqual(linked.to_text(),
                         "Phim tối thứ Bảy -> Cà phê sáng -> V-League vòng 5 -> Thời sự 19h -> None")
        self.assertEqual(linked.tail.data, "Thời sự 19h")

    def test_add_sixth_item(self):
        linked = ContinueList(make_list())
        linked.watch("Chương trình 5")
        removed = linked.watch("Chương trình 6")
        self.assertEqual(removed, "Phim tối thứ Bảy")
        self.assertEqual(linked.count(), 5)
        self.assertEqual(linked.tail.data, "Thời sự 19h")

    def test_open_same_head(self):
        linked = ContinueList(make_list())
        linked.watch("Cà phê sáng")
        self.assertEqual(linked.count(), 4)
        self.assertEqual(linked.head.data, "Cà phê sáng")

    def test_empty_and_single_node(self):
        linked = ContinueList()
        linked.add_first("Tin mới")
        self.assertEqual(linked.head, linked.tail)
        self.assertTrue(linked.remove("Tin mới"))
        self.assertIsNone(linked.head)
        self.assertIsNone(linked.tail)
        self.assertFalse(linked.remove("Không có"))

    def test_remove_tail(self):
        linked = ContinueList(make_list())
        self.assertTrue(linked.remove("Phim tối thứ Bảy"))
        self.assertEqual(linked.tail.data, "Thời sự 19h")
        self.assertIsNone(linked.tail.next)

    def test_cli(self):
        input_data = "1\n2\nThời sự 19h\n2\n\n2\n" + "A" * 41 + "\n9\n5\n"
        result = subprocess.run(
            [sys.executable, "main.py"],
            input=input_data,
            text=True,
            capture_output=True
        )
        self.assertIn("Có 4 chương trình", result.stdout)
        self.assertIn("Đang xem: Thời sự 19h.", result.stdout)
        self.assertIn("Tên chương trình không được để trống.", result.stdout)
        self.assertIn("Tên chương trình không được dài hơn 40 ký tự.", result.stdout)
        self.assertIn("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.", result.stdout)
        self.assertIn("Đã thoát chương trình.", result.stdout)


if __name__ == "__main__":
    unittest.main()
