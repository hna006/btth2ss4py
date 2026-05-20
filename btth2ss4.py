print("----BAO CAO DOANH THU TUAN----")
total_revenue =0
day =0
for nbr_day in range(1,8):
    inmoney =int(input(f"Nhap doanh thu Ngay{nbr_day}:"))
    total_revenue +=inmoney
    if inmoney >=5000000:
        day +=1
inmoney_avg =total_revenue //7
print("----BAO CAO DOANH THU TUAN----")
print("Tong doanh thu tuan:",total_revenue,"VND")
print("Doanh thu trung binh moi ngay:", inmoney_avg,"VND")
print("So ngay dat doanh thu muc tieu (>5,000,000 VND):",day, "ngay")
