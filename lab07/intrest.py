def investment_value(start, interest_rate, tax_rate, deposit, years, compounds_per_year=1):
    balance = start
    rate_per_period = interest_rate / compounds_per_year
    for _ in range(years * compounds_per_year):
        interest_earned = balance * rate_per_period
        taxes = interest_earned * tax_rate
        balance += (interest_earned - taxes)
        balance += deposit / compounds_per_year
    return balance


def years_to_reach_goal(start, interest_rate, tax_rate, deposit, goal, compounds_per_year=1):
    periods = 0
    balance = start
    rate_per_period = interest_rate / compounds_per_year
    while balance < goal:
        interest_earned = balance * rate_per_period
        taxes = interest_earned * tax_rate
        balance += (interest_earned - taxes)
        balance += deposit / compounds_per_year
        periods += 1
    return periods / compounds_per_year


# Experiments
print("Annually:     ", round(investment_value(1000, 0.08, 0.2, 100, 10, 1)))
print("Quarterly:    ", round(investment_value(1000, 0.08, 0.2, 100, 10, 4)))
print("Monthly:      ", round(investment_value(1000, 0.08, 0.2, 100, 10, 12)))

print("Years (annual):  ", years_to_reach_goal(1000, 0.24, 0, 0, 2000, 1))
print("Years (monthly): ", years_to_reach_goal(1000, 0.24, 0, 0, 2000, 12))