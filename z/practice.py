balance = 500000
intrest_rate = -0.075
years = 20

for years in range(1, years + 1):
    intrest_earned = balance * intrest_rate
    balance += intrest_earned
    print(f'at year {years} you have {balance:.2f}')