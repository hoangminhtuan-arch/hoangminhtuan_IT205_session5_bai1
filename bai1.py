branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1) :
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1)  :
        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")

# vòng lặp ngoài ta nên duyêth theo chi nhánh và vòng lặp trong ta nên duyệt theo tháng
