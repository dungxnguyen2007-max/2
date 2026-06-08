orders = [
    {
        "id": "HD01",
        "name": "Dai ly Hoang Long",
        "price": 45000000,
        "status": "Paid"
    },
    {
        "id": "HD02",
        "name": "Tap hoa Minh Thu",
        "price": 15000000,
        "status": "Unpaid"
    }
]


def tinh_doanh_thu(orders):
    tong_doanh_thu = 0

    for order in orders:
        if order["status"] == "Paid":
            tong_doanh_thu += order["price"]

    if tong_doanh_thu >= 100000000:
        phan_tram_chiet_khau = 5
    else:
        phan_tram_chiet_khau = 0

    tien_chiet_khau = tong_doanh_thu * phan_tram_chiet_khau / 100

    return tong_doanh_thu, phan_tram_chiet_khau, tien_chiet_khau


def menu():
    print("\n======= MENU QUAN LY DON HANG =======")
    print("1. Xem danh sach don hang")
    print("2. Them don hang moi")
    print("3. Cap nhat trang thai thanh toan")
    print("4. Tinh doanh thu va chiet khau")
    print("5. Thoat")

    return input("Chon chuc nang (1-5): ")


def hien_thi_don_hang():
    if len(orders) == 0:
        print("Danh sach don hang dang trong!")
        return

    print("\n" + "=" * 70)
    print(f"{'Ma HD':<10}{'Ten Dai Ly':<25}{'Gia Tri':>15}{'Trang Thai':>15}")
    print("-" * 70)

    for order in orders:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<25}"
            f"{order['price']:>15,}"
            f"{order['status']:>15}"
        )

    print("=" * 70)


def nhap_so_tien():
    while True:
        try:
            so_tien = int(input("Nhap gia tri don hang: "))

            if so_tien <= 0:
                print("Gia tri phai lon hon 0!")
                continue

            return so_tien

        except ValueError:
            print("Vui long nhap so nguyen!")


def them_don_hang():
    print("\n--- THEM DON HANG MOI ---")

    while True:
        ma_hd = input("Nhap ma don hang: ").strip().upper()

        if ma_hd == "":
            print("Ma don hang khong duoc de trong!")
            continue

        trung_ma = False

        for order in orders:
            if order["id"] == ma_hd:
                trung_ma = True
                break

        if trung_ma:
            print("ERR-01: Ma don hang da ton tai!")
        else:
            break

    while True:
        ten_dai_ly = input("Nhap ten dai ly: ").strip()

        if ten_dai_ly == "":
            print("Ten dai ly khong duoc de trong!")
        else:
            break

    gia_tri = nhap_so_tien()

    new_order = {
        "id": ma_hd,
        "name": ten_dai_ly,
        "price": gia_tri,
        "status": "Unpaid"
    }

    orders.append(new_order)

    print("Them don hang thanh cong!")


def cap_nhat_thanh_toan():
    if len(orders) == 0:
        print("Danh sach don hang dang trong!")
        return

    ma_tim = input("Nhap ma don hang can cap nhat: ").strip().upper()

    found = None

    for order in orders:
        if order["id"] == ma_tim:
            found = order
            break

    if found is None:
        print("ERR-03: Khong tim thay ma don hang!")
        return

    if found["status"] == "Paid":
        print("ERR-04: Don hang da thanh toan truoc do!")
        return

    found["status"] = "Paid"

    print("Cap nhat trang thai thanh toan thanh cong!")


def hien_thi_doanh_thu():
    tong, phan_tram, tien_ck = tinh_doanh_thu(orders)

    print("\n===== BAO CAO DOANH THU =====")
    print(f"Tong doanh thu      : {tong:,} VND")
    print(f"Ty le chiet khau   : {phan_tram}%")
    print(f"Tien chiet khau    : {tien_ck:,.0f} VND")


while True:
    choice = menu()

    if choice == "1":
        hien_thi_don_hang()

    elif choice == "2":
        them_don_hang()

    elif choice == "3":
        cap_nhat_thanh_toan()

    elif choice == "4":
        hien_thi_doanh_thu()

    elif choice == "5":
        print("Cam on ban da su dung chuong trinh!")
        break

    else:
        print("Lua chon khong hop le!")