money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов

months_count = 0
current_spend = spend
balance = money_capital

# Месяц засчитывается,  если денег (накопления + зарплата) хватает на траты этого месяца
while balance + salary - current_spend >= 0:
    balance += salary - current_spend
    months_count += 1
    current_spend *= 1 + increase

print("Количество месяцев, которое можно протянуть без долгов:", months_count)

