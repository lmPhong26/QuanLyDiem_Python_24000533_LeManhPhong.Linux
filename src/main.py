import csv
from pathlib import Path


# Ham doc du lieu sinh vien tu file CSV
def doc_du_lieu():
    duong_dan = Path(__file__).resolve().parent.parent / "data" / "sinhvien.csv"
    danh_sach = []

    try:
        with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            cot_can_co = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}

            if not cot_can_co.issubset(reader.fieldnames or []):
                print("Loi: Thieu cot du lieu trong file CSV!")
                return danh_sach

            for dong, sv in enumerate(reader, start=2):
                try:
                    diem_python = float(sv["diem_python"])
                    diem_cSDL = float(sv["diem_cSDL"])

                    if not (0 <= diem_python <= 10 and
                            0 <= diem_cSDL <= 10):
                        raise ValueError("Diem phai tu 0 den 10")

                    danh_sach.append({
                        "ma_sv": sv["ma_sv"],
                        "ho_ten": sv["ho_ten"],
                        "diem_python": diem_python,
                        "diem_cSDL": diem_cSDL
                    })

                except (ValueError, TypeError):
                    print(f"Canh bao: Du lieu khong hop le tai dong {dong}!")

    except FileNotFoundError:
        print("Loi: Khong tim thay file sinhvien.csv!")

    return danh_sach


# Ham tinh diem trung binh
def tinh_diem_trung_binh(diem_python, diem_cSDL):
    return (diem_python + diem_cSDL) / 2


# Ham xep loai sinh vien
def xep_loai(diem_trung_binh):
    if diem_trung_binh >= 8.0:
        return "Gioi"
    elif diem_trung_binh >= 6.5:
        return "Kha"
    elif diem_trung_binh >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


# Ham hien thi danh sach sinh vien
def hien_thi_danh_sach(danh_sach):
    print("\n========== DANH SACH DIEM SINH VIEN ==========")
    print("{:<10} {:<20} {:>10} {:>10} {:>10} {:<12}".format(
        "Ma SV", "Ho ten", "Python", "CSDL", "DTB", "Xep loai"
    ))

    for sv in danh_sach:
        dtb = tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_cSDL"]
        )

        print("{:<10} {:<20} {:>10.2f} {:>10.2f} {:>10.2f} {:<12}".format(
            sv["ma_sv"], sv["ho_ten"],
            sv["diem_python"], sv["diem_cSDL"],
            dtb, xep_loai(dtb)
        ))


# Ham tim sinh vien co diem trung binh cao nhat
def tim_sinh_vien_cao_nhat(danh_sach):
    if not danh_sach:
        print("\nKhong co du lieu sinh vien hop le!")
        return

    diem_cao_nhat = max(
        tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        for sv in danh_sach
    )

    print("\n========== SINH VIEN CO DIEM CAO NHAT ==========")

    
    for sv in danh_sach:
        dtb = tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_cSDL"]
        )

        if dtb == diem_cao_nhat:
            print(f"{sv['ma_sv']} - {sv['ho_ten']} - DTB: {dtb:.2f}")

def main():
    danh_sach = doc_du_lieu()

    if not danh_sach:
        print("Khong co sinh vien de hien thi!")
        ghi_bao_cao(danh_sach)
        return

    hien_thi_danh_sach(danh_sach)
    tim_sinh_vien_cao_nhat(danh_sach)
    ghi_bao_cao(danh_sach)

# Ham tao bao cao thong ke
def ghi_bao_cao(danh_sach):
    duong_dan = Path(__file__).resolve().parent.parent / "result" / "baocao.txt"

    if not danh_sach:
        noi_dung = "Khong co du lieu sinh vien hop le."
    else:
        diem_cao_nhat = max(
            tinh_diem_trung_binh(
                sv["diem_python"], sv["diem_cSDL"]
            )
            for sv in danh_sach
        )

        noi_dung = "========== BAO CAO THONG KE ==========\n"
        noi_dung += f"Tong so sinh vien: {len(danh_sach)}\n"
        noi_dung += f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}\n"
        noi_dung += "Sinh vien dat ket qua cao nhat:\n"

        for sv in danh_sach:
            dtb = tinh_diem_trung_binh(
                sv["diem_python"], sv["diem_cSDL"]
            )

            if dtb == diem_cao_nhat:
                noi_dung += (
                    f"{sv['ma_sv']} - {sv['ho_ten']} "
                    f"- Diem trung binh: {dtb:.2f}\n"
                )

    with open(duong_dan, "w", encoding="utf-8") as file:
        file.write(noi_dung)

    print("\nDa luu bao cao tai result/baocao.txt")

if __name__ == "__main__":
    main()
