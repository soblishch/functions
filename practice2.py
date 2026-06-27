# TAX_RATE = 0.20
#
# def calculate_price(price):
#     final_price = price + price * TAX_RATE
#     return final_price
# print(f"Final price: {calculate_price(200)}")



# BASE_DISCOUNT = 0.05
#
# def calculate_discount(price):
#     discount = price - price * BASE_DISCOUNT
#     return discount
#
# def calculate_discount_vip(price):
#     vip_discount = 0.2
#     discount = price - price * vip_discount
#     return discount
#
#
# print(calculate_discount(100))
# print(calculate_discount_vip(100))

# multiply =  lambda x: x*2
#
# double_two = multiply(2)
# print(double_two)


# transactions_uah = [1200, 450, 890, 15000, 320, 50]
# transactions_usd = list(map(lambda t: round(t/41.5, 2), transactions_uah))
# print(transactions_usd)

# raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]
# clear_salaries = list(map(lambda s: int(s.strip()), raw_salaries))
# print(*clear_salaries)

# transactions = [50, 1500, 3200,  15000, 320, 50]
# suspicious_transactions = list(map(lambda t: t <100 or t > 20000, transactions))
# print(suspicious_transactions)


# clients = ["Олександр", "Яна", "Костянтин", "Іван", "Марія"]
#
# sorted_clients = list(sorted(clients, key = lambda name: len(name)))
# print(sorted_clients)

