import math
import sys
import expense_tracker
from expense_tracker import expensesList
from datetime import date

# Ensure all the information is interger and higher than 0
def testValue(prompt):
    while True:
        try:
            number = int(input(prompt))
            if number <= 0:
                raise ValueError("You must enter only numbers or higher than 0")
            return number
        except ValueError:
            print("You must enter only numbers and higher than 0")
    
# The percentage input must in range from 0 to 100
def testPercent(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 1 <= value <= 100:
                return value
            print("Please enter a number from 1 to 100.")
        except ValueError:
            print("Please enter only numbers.")


# Change months into specific year
def specificMonth(month):
    y = month//12
    m = month%12

    if month >= 12:
        return f"{y} years, {m} months"
    elif 1 <= month < 12:
        return f"{m} months"
    elif month < 1:
        return f"{round(month*30)} days"
        


# Calculate the plan with different percentage
def calculate_plan_toPercent (save_percent,money_available,remaining_aim):
    exact_money_needed = money_available * (save_percent / 100)
    moneyNeeded = round(exact_money_needed)
    time = remaining_aim / exact_money_needed if remaining_aim > 0 and exact_money_needed > 0 else 0

    if time > 1:
        time = math.ceil(time)

    return moneyNeeded,time

# Calculate the plan with different time
def calculate_plan_toTime (time,remaining_aim,money_available):
    exact_money_needed = remaining_aim / time if time > 0 else 0
    moneyNeeded = round(exact_money_needed)
    save_percent = (exact_money_needed / money_available) * 100

    return moneyNeeded,save_percent

# Calculate the average expense base the most recent 3 months
def average_expense_monthly (expensesList):
    costs  = []
    today = date.today()
    month_index = today.year * 12 + today.month - 1 # Change year/month into the number of months from year 0
    for i in range(1,4):
        previous_month = month_index - i
        month = previous_month % 12 + 1
        year = previous_month // 12
        total = expense_tracker.total_by_date(year,month,expensesList)

        if total != 0:
            costs.append(total)
    if costs:
        costMonthly = round(sum(costs)/len(costs))
    else:
        costMonthly = 0

    return costMonthly


    
# Input basic information
print("Enter your finance information")

incomeMonthly = testValue("Monthly income: ")
moneyCur = testValue("The amount of money left at the moment: ")
aim = testValue("The price of the product: ")
costMonthly = average_expense_monthly(expensesList)
if costMonthly == 0:
    costMonthly = testValue("Please enter your monthly expense")


# First check costMonthly and incomeMonthly
if costMonthly >= incomeMonthly: 
    print("Warning: Your expenses are higher than or equal to your income. You cannot save money!")
    sys.exit()
if aim <= moneyCur:
    print("You already have enough money to buy your stuff")
    sys.exit()


# Default setting
save_percent = 30.0
money_available = incomeMonthly - costMonthly
remaining_aim = aim - moneyCur

moneyNeeded,time = calculate_plan_toPercent (save_percent,money_available,remaining_aim)

print("\n=== INITIAL RESULT ===")
print(f"Average expense: {costMonthly}")
print(f"Monthly saving amount (30%): {moneyNeeded}")
print(f"Estimated time: {specificMonth(time)}")
print("This result may not match your actual routine, so you can change your expense")
print("======================\n")

# Choices of time or proportion
while True:
    print("What do you want to change?")
    print("1. Increase/Decrease saving percentage")
    print("2. Increase/Decrease needed time")
    print("3. Change monthly expense")
    print("4. Exit program")

    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 0 < choice <= 4:
                break
            raise ValueError
        except ValueError:
            print("Please enter only numbers from 1 to 4")

    if choice == 4:
        print("Closing the program...")
        break
    elif choice == 1:
        save_percent = testPercent("Enter the percentage you want: ")
        moneyNeeded,time = calculate_plan_toPercent (save_percent,money_available,remaining_aim)
    elif choice == 2:
        time = int(testValue("Enter how long do you want to save money (month): "))
        moneyNeeded,save_percent = calculate_plan_toTime (time,remaining_aim,money_available)
    elif choice == 3:
        costMonthly = testValue("Please enter your monthly expense: ")
        money_available = incomeMonthly - costMonthly
        moneyNeeded,time = calculate_plan_toPercent (save_percent,money_available,remaining_aim)

    # New result
    print("======================\n")
    print("NEW CALCULATION RESULT:")
    print(f"Average expense: {costMonthly}")
    print(f"Money available: {money_available}")
    print(f"Target saving percentage: {save_percent:.1f}%")
    print(f"Monthly saving amount: {moneyNeeded}")
    print(f"Estimated time: {specificMonth(time)}")
    print("This result may not match your actual routine, so you can change your expense")
    print("======================\n")
