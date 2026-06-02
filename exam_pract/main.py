def calculate_tax(money):
    tax_rate = 0.15
    tax = money * tax_rate
    return tax
def main():
    income = float(input("Enter your income: "))
    tax_amount = calculate_tax(income)
    print(f"The tax on your income is: {tax_amount}")