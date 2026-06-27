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

def calculate_credit(money, sum_debt):
    index = sum_debt / money * 100

    if money < sum_debt or money == 0:
        return False
    elif index > 40:
        return False
    else:
        return True

income = 40000
debt = 18000

# result = calculate_credit(income, debt)
#
# print(result)

if calculate_credit(income, debt):
    print("can get loan")
else:
    print("no")