import csv
from pathlib import Path


def doc_du_lieu(duong_dan_file="data/sinhvien.csv"):
    """Đọc dữ liệu sinh viên từ tệp CSV bằng thư viện csv."""
    file_path = Path(duong_dan_file)
    if not file_path.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {duong_dan_file}")

    danh_sach_sv = []
    with open(file_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for dong, row in enumerate(reader, start=2):
            ma_sv = (row.get("ma_sv") or "").strip()
            ho_ten = (row.get("ho_ten") or "").strip()
            try:
                diem_python = float((row.get("diem_python") or "").strip())
                diem_csdl = float((row.get("diem_csdl") or "").strip())
            except ValueError as exc:
                raise ValueError(f"Dòng {dong}: Điểm không hợp lệ.") from exc

            if not (0.0 <= diem_python <= 10.0) or not (0.0 <= diem_csdl <= 10.0):
                raise ValueError(f"Dòng {dong}: Điểm phải nằm trong khoảng 0 đến 10.")

            danh_sach_sv.append({
                "ma_sv": ma_sv,
                "ho_ten": ho_ten,
                "diem_python": diem_python,
                "diem_csdl": diem_csdl,
            })

    return danh_sach_sv


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Tính điểm trung bình: (Điểm Python + Điểm CSDL) / 2."""
    return round((diem_python + diem_csdl) / 2, 2)


def xep_loai(diem_tb):
    """Xếp loại: Giỏi (>= 8.0), Khá (6.5 - <8.0), Trung bình (5.0 - <6.5), Yếu (< 5.0)."""
    if diem_tb >= 8.0:
        return "Giỏi"
    if diem_tb >= 6.5:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"


def tim_diem_cao_nhat(danh_sach_sv):
    """Tìm và trả về điểm trung bình cao nhất cùng danh sách sinh viên đạt điểm đó."""
    if not danh_sach_sv:
        return None, []
    diem_max = max(sv["diem_tb"] for sv in danh_sach_sv)
    ds_top = [sv for sv in danh_sach_sv if sv["diem_tb"] == diem_max]
    return diem_max, ds_top


def main():
    try:
        ds_sv = doc_du_lieu()
        if not ds_sv:
            print("Thông báo: Tệp dữ liệu không có sinh viên nào.")
            return

        for sv in ds_sv:
            sv["diem_tb"] = tinh_diem_trung_binh(sv["diem_python"], sv["diem_csdl"])
            sv["xep_loai"] = xep_loai(sv["diem_tb"])
            print(
                f"{sv['ma_sv']} | {sv['ho_ten']} | "
                f"Python: {sv['diem_python']} | CSDL: {sv['diem_csdl']} | "
                f"ĐTB: {sv['diem_tb']} | Xếp loại: {sv['xep_loai']}"
            )

        diem_max, ds_top = tim_diem_cao_nhat(ds_sv)
        print("\nSinh viên có điểm trung bình cao nhất:")
        for sv in ds_top:
            print(
                f"- {sv['ma_sv']} | {sv['ho_ten']} | "
                f"ĐTB: {diem_max} | Xếp loại: {sv['xep_loai']}"
            )
    except (FileNotFoundError, ValueError) as exc:
        print(f"Thông báo: {exc}")


if __name__ == "__main__":
    main()
