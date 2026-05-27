revenue = 0 
total_revenue = 0 
count = 0 
for i in range(7):
    revenue = int(input(f'Nhập vào doanh thu ngày {i+1}: '))
    if revenue < 0 :
        print('Vui lòng doanh thu không nhập số âm !!')
        exit()
    total_revenue = total_revenue + revenue 
    if revenue >= 5000000:
        count += 1 

print('--- BÁO CÁO DOANH THU TUẦN RIKKEI STRORE ---')
print(f'Tổng doanh thu cả tuần: {total_revenue} VND')
print(f'Doanh thu trong bình mỗi ngày: {total_revenue/7} VND')
print(f'Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {count} ngày')