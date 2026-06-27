# TAX_RATE = 0.20
#
# def calculate_price(price):
#     final_price = price + price * TAX_RATE
#     return final_price
# print(f"Final price: {calculate_price(200)}")



BASE_DISCOUNT = 0.05

def calculate_discount(price):
    discount = price - price * BASE_DISCOUNT
    return discount

def calculate_discount_vip(price):
    vip_discount = 0.2
    discount = price - price * vip_discount
    return discount


print(calculate_discount(100))
print(calculate_discount_vip(100))
