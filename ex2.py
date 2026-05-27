total_revenue = 0
count = 0

for i in range(1,8):
    revenue = int(input(f"Nhập doanh thu ngày {i} la: "))
    total_revenue += revenue
    if revenue >= 5000000 :
        count += 1
        
print ("-- BÁO CÁO DOANH THU TUẦN RIKKEI STORE---")
print ("Tổng doanh thu cả tuần ",total_revenue)
print ("Doanh thu trung bình mỗi ngày: ", total_revenue / 7)
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {count} ngày ")


