import unittest
from src.main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.5), 7.75)
        self.assertEqual(tinh_diem_trung_binh(9.0, 8.5), 8.75)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.75), "Giỏi")
        self.assertEqual(xep_loai(7.75), "Khá")
        self.assertEqual(xep_loai(5.25), "Trung bình")
        self.assertEqual(xep_loai(4.3), "Yếu")


if __name__ == "__main__":
    unittest.main()
