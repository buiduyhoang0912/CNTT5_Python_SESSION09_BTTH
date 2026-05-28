branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

target_achieved = [
    True,
    True,
    False,
    True,
    False
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém")
    print("4. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn (1-4): ")

    match lua_chon:

        case "1":

            print("\nBÁO CÁO DOANH THU")
            print("-"*60)
            for i in range(len(branch_names)):
                if target_achieved[i]:
                    trang_thai = "Đạt"

                else:
                    trang_thai = "Không Đạt"

                print("Chi nhánh:",branch_names[i])
                print("Doanh thu:",daily_revenues[i])
                print("Trạng thái:",trang_thai)
                print("-"*60)

            tong = sum(daily_revenues)

            print("Tổng doanh thu:",tong)

        case "2":
            doanh_thu_lon_nhat = max(daily_revenues)
            doanh_thu_nho_nhat = min(daily_revenues)
            vi_tri_lon_nhat = (daily_revenues.index(doanh_thu_lon_nhat))
            vi_tri_nho_nhat = (daily_revenues.index(doanh_thu_nho_nhat))

            print("\nChi nhánh cao nhất:")
            print(branch_names[vi_tri_lon_nhat])
            print(doanh_thu_lon_nhat)
            print("\nChi nhánh thấp nhất:")
            print(branch_names[vi_tri_nho_nhat])
            print(doanh_thu_nho_nhat)

        case "3":
            failed_branches = []
            for i in range(len(branch_names)):
                if (target_achieved[i]== False):
                    failed_branches.append(branch_names[i])

            print("\nChi nhánh không đạt:")

            for ten in failed_branches:

                print(ten)

        case "4":

            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        case _:
            print("[Lỗi] Lựa chọn không hợp lệ")
            continue