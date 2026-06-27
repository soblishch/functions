# def calculate_expr (x):
#     result = x ** 2 + 2
#     return result
#
# a = calculate_expr(3)
# print(a)


# def calculate_profit(rev, costs):
#     if costs > rev:
#         return rev - costs
#
#     return (rev - costs) - (rev - costs) * 0,18
#
# revenue = 500000
# fixed_costs = 350000
#
# net_profit = calculate_profit(revenue, fixed_costs)
#
# def calculate_credit(money, sum_debt):
#     index = sum_debt / money * 100
#
#     if money < sum_debt or money == 0:
#         return False
#     elif index > 40:
#         return False
#     else:
#         return True
#
# income = 40000
# debt = 18000

# result = calculate_credit(income, debt)
#
# print(result)

# if calculate_credit(income, debt):
#     print("can get loan")
# else:
#     print("no")

# def converter(amount, r, fee_percent = 0):
#     total_suma = amount * r
#     fee = total_suma * fee_percent
#     return total_suma - fee
#
# suma = 1000
# rate = 45
#
# print(f"your money is: {converter(suma, rate, 0.03)}")


def calculate_bonus(suma, rate, min_bonus = 1500):
    bonus = suma * rate
    if bonus < min_bonus:
        return min_bonus
    else:
        return bonus

print(f" Manager 1: {calculate_bonus(50000, 0.05)}")
print(f" Manager 2: {calculate_bonus(10000, 0.05, 3000)}")