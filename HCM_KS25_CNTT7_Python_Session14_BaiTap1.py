def calculate_final_price(price, discount, shipping_fee):
     total = price - (price * discount) + shipping_fee
     return total

final_price  = calculate_final_price(100000, 0.1 ,15000 )


print(f'Tổng tiền đơn hàng: {final_price}')

final_payment = final_price + 5000

print("Khách hàng cần thanh toán:", final_payment)