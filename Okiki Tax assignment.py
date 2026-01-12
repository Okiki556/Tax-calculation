# Personal Income Tax Calculator (2009 rates)

def compute_tax(status, income):
    # Tax brackets: (upper_limit, rate)
    brackets = {
        0: [(8350, 0.10), (33950, 0.15), (82250, 0.25), (171550, 0.28), (372950, 0.33), (float("inf"), 0.35)],  # Single
        1: [(16700, 0.10), (67900, 0.15), (137050, 0.25), (208850, 0.28), (372950, 0.33), (float("inf"), 0.35)], # Married filing jointly
        2: [(8350, 0.10), (33950, 0.15), (68525, 0.25), (104425, 0.28), (186475, 0.33), (float("inf"), 0.35)],  # Married filing separately
        3: [(11950, 0.10), (45500, 0.15), (117450, 0.25), (190200, 0.28), (372950, 0.33), (float("inf"), 0.35)]  # Head of household
    }

    tax = 0
    previous_limit = 0

    for limit, rate in brackets[status]:
        if income > limit:
            tax += (limit - previous_limit) * rate
            previous_limit = limit
        else:
            tax += (income - previous_limit) * rate
            break

    return tax


def main():
    print("Personal Income Tax Calculator (2009)")
    print("0 - Single filer")
    print("1 - Married filing jointly or qualifying widow(er)")
    print("2 - Married filing separately")
    print("3 - Head of household")

    status = int(input("Enter filing status (0-3): "))
    income = float(input("Enter taxable income: $"))

    if status not in [0, 1, 2, 3] or income < 0:
        print("Invalid input.")
        return

    tax = compute_tax(status, income)
    print(f"Your total tax is: ${tax:.2f}")


if __name__ == "__main__":
    main()
