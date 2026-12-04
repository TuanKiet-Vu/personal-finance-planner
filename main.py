import math
import sys
import expense_tracker
from expense_tracker import expensesList
from datetime import date

# Ensure all the information is interger and higher than 0
def read_positive_integer(prompt_text):
    while True:
        try:
            entered_number = int(input(prompt_text))
            if entered_number <= 0:
                raise ValueError("You must enter only numbers or higher than 0")
            return entered_number
        except ValueError:
            print("You must enter only numbers and higher than 0")
    
# The percentage input must in range from 0 to 100
def read_percentage(prompt_text):
    while True:
        try:
            percentage = float(input(prompt_text))
            if 1 <= percentage <= 100:
                return percentage
            print("Please enter a number from 1 to 100.")
        except ValueError:
            print("Please enter only numbers.")


# Change months into specific year
def specificMonth(month):
    years = month // 12
    remaining_months = month % 12

    if month >= 12:
        return f"{years} years, {remaining_months} months"
    elif 1 <= month < 12:
        return f"{remaining_months} months"
    elif 0 < month < 1:
        return f"{round(month*30)} days"
        


# Calculate the plan with different percentage
def calculate_plan_from_savings_rate(monthly_savings_rate_percent, monthly_disposable_income, remaining_amount_needed):
    exact_monthly_savings_amount = monthly_disposable_income * (monthly_savings_rate_percent / 100)
    monthly_savings_amount = round(exact_monthly_savings_amount)
    months_to_goal = months_to_reach(remaining_amount_needed, monthly_disposable_income, exact_monthly_savings_amount)

    if months_to_goal > 1:
        months_to_goal = math.ceil(months_to_goal)
    
    return monthly_savings_amount, months_to_goal

# Calculate the plan with different time
def calculate_plan_from_duration(months_to_goal, remaining_amount_needed, monthly_disposable_income):
    exact_monthly_savings_amount = remaining_amount_needed / months_to_goal if months_to_goal > 0 else 0
    monthly_savings_amount = round(exact_monthly_savings_amount)
    monthly_savings_rate_percent = (exact_monthly_savings_amount / monthly_disposable_income) * 100

    return monthly_savings_amount, monthly_savings_rate_percent

# Calculate the average expense base the most recent 3 months
def calculate_average_monthly_expenses(expensesList):
    monthly_expense_totals = []
    today = date.today()
    month_index = today.year * 12 + today.month - 1 # Change year/month into the number of months from year 0
    for i in range(1,4):
        previous_month_index = month_index - i
        month = previous_month_index % 12 + 1
        year = previous_month_index // 12
        monthly_expense_total = expense_tracker.total_by_date(year, month, expensesList)

        if monthly_expense_total != 0:
            monthly_expense_totals.append(monthly_expense_total)
    if monthly_expense_totals:
        monthly_expenses = round(sum(monthly_expense_totals) / len(monthly_expense_totals))
    else:
        monthly_expenses = 0

    return monthly_expenses

def months_to_reach(target, current, per_month):
    need = target - current

    if need<=0 and need<=per_month:
        return 0 #You already have enough money

    return math.ceil(need/per_month)

def track_saving_table(target, current, per_month):
    if current >= target:
        print("You already have enough money to buy your thing")
        return
    elif per_month == 0:
        print("You can not reach your goal without savings")
        return 
    
    print(f"{'Year':>5} | {'Month':>5} | {'Balance':>15} | {'Remaining':>15}")
    months_to_goal = months_to_reach(target,current,per_month)

    today = date.today()
    month_index = today.year*12 + today.month - 1
    remaining = target

    for i in range(1,months_to_goal+1):
        next_month_index = month_index + i
        month = next_month_index % 12 + 1
        year = next_month_index // 12

        current = current+per_month
        remaining = target-current if target>current else 0
        print(f"{year:>5} | {month:>5} | {current:>15} | {remaining:>15}")
          


    
# Input basic information
print("Enter your finance information")

monthly_income = read_positive_integer("Monthly income: ")
current_savings = read_positive_integer("The amount of money left at the moment: ")
target_price = read_positive_integer("The price of the product: ")
monthly_expenses = calculate_average_monthly_expenses(expensesList)
if monthly_expenses == 0:
    monthly_expenses = read_positive_integer("Please enter your monthly expense")


# First check costMonthly and incomeMonthly
if monthly_expenses >= monthly_income: 
    print("Warning: Your expenses are higher than or equal to your income. You cannot save money!")
    sys.exit()
if target_price <= current_savings:
    print("You already have enough money to buy your stuff")
    sys.exit()


# Default setting
monthly_savings_rate_percent = 30.0
monthly_disposable_income = monthly_income - monthly_expenses
remaining_amount_needed = target_price - current_savings

monthly_savings_amount, months_to_goal = calculate_plan_from_savings_rate(monthly_savings_rate_percent, monthly_disposable_income, remaining_amount_needed)

if months_to_goal > 0:
    print("\n=== INITIAL RESULT ===")
    print(f"Average expense: {monthly_expenses}")
    print(f"Monthly saving amount (30%): {monthly_savings_amount}")
    print(f"Estimated time: {specificMonth(months_to_goal)}")
    print("This result may not match your actual routine, so you can change your expense")
    print("======================\n")
else:
    print("You already have enough money to buy this item.")

# Choices of time or proportion
while True:
    print("What do you want to change?")
    print("1. Increase/Decrease saving percentage")
    print("2. Increase/Decrease needed time")
    print("3. Change monthly expense")
    print("4. Exit program")

    while True:
        try:
            menu_choice = int(input("Enter your choice: "))
            if 0 < menu_choice <= 4:
                break
            raise ValueError
        except ValueError:
            print("Please enter only numbers from 1 to 4")

    if menu_choice == 4:
        print("Closing the program...")
        break

    elif menu_choice == 1:
        monthly_savings_rate_percent = read_percentage("Enter the percentage you want: ")
        monthly_savings_amount, months_to_goal = calculate_plan_from_savings_rate(monthly_savings_rate_percent, monthly_disposable_income, remaining_amount_needed)

    elif menu_choice == 2:
        months_to_goal = read_positive_integer("Enter how long do you want to save money (month): ")
        monthly_savings_amount, monthly_savings_rate_percent = calculate_plan_from_duration(months_to_goal, remaining_amount_needed, monthly_disposable_income)

    elif menu_choice == 3:
        monthly_expenses = read_positive_integer("Please enter your monthly expense: ")
        monthly_disposable_income = monthly_income - monthly_expenses
        monthly_savings_amount, months_to_goal = calculate_plan_from_savings_rate(monthly_savings_rate_percent, monthly_disposable_income, remaining_amount_needed)

    # New result
    if months_to_goal > 0:
        print("======================\n")
        print("NEW CALCULATION RESULT:")
        print(f"Average expense: {monthly_expenses}")
        print(f"Money available: {monthly_disposable_income}")
        print(f"Target saving percentage: {monthly_savings_rate_percent:.1f}%")
        print(f"Monthly saving amount: {monthly_savings_amount}")
        print(f"Estimated time: {specificMonth(months_to_goal)}")
        print("This result may not match your actual routine, so you can change your expense")
        print("======================\n")
    else:
        print("You already have enough money to buy this item.")
