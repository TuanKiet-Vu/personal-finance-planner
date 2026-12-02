import math
import sys
import expense_tracker
from expense_tracker import expensesList
from datetime import date,datetime,timedelta

# Ensure all the information is interger and higher than 0
def testValue(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number < 0:
                raise ValueError("You must enter only numbers and higher than 0")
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
    else:
        return f"{m} months"


# Calculate the plan with the given percentage of income
def calculate_plan_toPercent (save_percent,money_available,remaining_aim):
    moneyNeeded = money_available * (save_percent / 100)
    time = math.ceil(remaining_aim / moneyNeeded) if remaining_aim > 0 else 0

    return moneyNeeded,time

# Calculate the plan with the given time
def calculate_plan_toTime (time,remaining_aim,money_available):
    moneyNeeded = remaining_aim / time if time > 0 else 0
    save_percent = (moneyNeeded / money_available) * 100

    return moneyNeeded,save_percent


# Input basic information
print("Enter your finance information")

incomeMonthly = testValue("Monthly income: ")
moneyCur = testValue("The amount of money left at the moment: ")
aim = testValue("The price of the product: ")

# Calculate the average expense base the most recent 3 months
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
    costMonthly = sum(costs)/len(costs)
else:
    print("We need more information")
    sys.exit()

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
print(f"The amount of money you need to save monthly (30%): {moneyNeeded:.2f}")
print(f"Estimated time: {specificMonth(time)}")
if expensesList:
    print("Your expenses this month:")
    for item in expensesList:
        print(f"{item['name']} : {item['amount']:.2f}")
else:
    print("You don't have any expense this month (GOOD JOB BOY)!!\n")
print("======================\n")

# Choices of time or proportion
while True:
    print("What do you want to change?")
    print("1. Increase/Decrease saving percentage")
    print("2. Increase/Decrease needed time")
    print("3. Exit program")

    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 0 < choice <= 3:
                break
            raise ValueError
        except ValueError:
            print("Please enter only numbers from 1 to 3")

    if choice == 3:
        print("Closing the program...")
        break
    elif choice == 1:
        save_percent = testPercent("Enter the percentage you want: ")
        moneyNeeded,time = calculate_plan_toPercent (save_percent,money_available,remaining_aim)
    elif choice == 2:
        time = int(testValue("Enter how long do you want to save money (month): "))
        moneyNeeded,save_percent = calculate_plan_toTime (time,remaining_aim,money_available)
        
    # New result
    print("======================\n")
    print("NEW CALCULATION RESULT:")
    print(f"- Target saving percentage: {save_percent:.1f}%")
    print(f"- Monthly saving amount: {moneyNeeded:.2f}")
    print(f"- Estimated time: {specificMonth(time)}")
    print("======================\n")
