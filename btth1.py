total_bill = int(input('Nhập tổng số tiền hóa đơn ban đầu: '))
if total_bill >= 500000:
    discount = total_bill * 10/100
    int(discount)
else:
    discount = 0
    int(discount)
total_price = total_bill - discount
int(total_price)

print('TỔng số tiền hóa đơn ban đầu: ', total_bill)
print('--- HÓA ĐƠN THANH TOÁN RIKKKEI STORE---')
print('Số tiền được giảm giá: ', discount)
print('Tổng tiền khách phải trả: ', total_price)