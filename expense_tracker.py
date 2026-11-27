from datetime import date,datetime

#test the input number 
def testValue(annoucement):
    while True:
        try:
            inp = float(input(annoucement))
            if inp < 0:
                raise ValueError
            
            return inp
        except ValueError:
            print("Enter your information again, please!")

#test the input date
def testDate(annoucement):
    while True:
        user_input = input(annoucement)
        if user_input == "":
            return date.today()
        
        try:
            user_input = datetime.strptime(user_input,"%d/%m/%Y").date()
            return user_input
        except ValueError:
            print("Invalid date, please enter again: \n")






#add another expense to list
def add_expense(expenses):
    print("Enter your expense. Ex: Food : 100000 25/12/2026")
    category = input("Enter the expense's name: ").strip().lower().title()

    if not category:
        return
    
    cost = testValue("Cost: ")
    time_input = testDate("Enter the date dd/mm/yyyy or leave it empty: ")
    note = input("Note: ")
    expenses.append({"name": category, "amount": cost, "date": time_input, "note" : note})

#Show all your expenses order by date increment
def show_all_expenses(expenses):
    if not expenses:
        print("You don't have any expenses\n")
        return
    
    expenses_sorted = sorted(expenses, key = lambda x:x["date"], reverse = False)
    print("---------Here's your expenses--------- ")
    for item in expenses_sorted:
        date_specific = item["date"].strftime('%d/%m/%Y')
        weekday = item["date"].strftime('%A')

        print(f'{weekday},{date_specific} | {item["name"]} : {int(item["amount"])}')
        if item["note"]:
            print(f'Note: {item["note"]}')
        print("")

    print("--------------------------------------")



def filter_expenses (year,month,expenses):
    filter_list = []
    for item in expenses:
            if (item["date"].month == month or month == 0) and (item["date"].year == year or year == 0):
                filter_list.append(item)
    return filter_list

def total_by_date (year,month,expenses):
    total_amount = 0
    filter_list = filter_expenses(year,month,expenses)

    for item in filter_list:
        total_amount += item["amount"]

    return total_amount


def total_by_category (expenses):
    total = {} # not repeated category and there's no date

    for item in expenses:
        name = item["name"].lower().strip().title()
        
        total[name] = total.get(name, 0) + item["amount"]
    #{food : 300}
    return total


def test_show_input (annouce):
    while True:
        try:
            inp = input(annouce)
            inp = inp.lower().strip()
            if inp not in ("month", "year", "category", "month/year"):
                raise ValueError("Please enter 'year' or 'month' or 'category' or 'month/year'")
            return inp  
        except ValueError:
            print("Please enter your information exactly!")
def test_show_date (annouce,show_by):
    while True:
        try:
            inp = int(input(annouce))
            if show_by == "year" and not (1000<=inp<=date.today().year):
                raise ValueError("You must enter the year in exact form")
            if show_by == "month" and (inp<=0 or inp>12):
                raise ValueError("You must enter the month in range 1 to 12")
            return inp
        except ValueError:
            print("Enter again your information please !")

def show_by_category_date (expenses):
    if not expenses:
        print("You do not have any expenses!")
        return
    
    show_by = test_show_input("Do you want to calculte the total amount by (month,year,category,month/year):")

    #sort by amount decrement
    if show_by == "category":
        result  = total_by_category(expenses)

        print("--------The total of expenses by category-------")
        sorted_total = dict(sorted(result.items(), key=lambda item: item[1], reverse=True))

        for name,amount in sorted_total.items():
            print(f"{name} : {amount:.2f}")

    elif show_by == "month":
        month = test_show_date("Enter month: ",show_by)
        year = date.today().year
        total  = total_by_date (year,month,expenses)

        print("--------The total of expenses by month-------")
        print(f"Your expense in the month {month} : {total}")

    elif show_by == "year":
        year = test_show_date("Enter year:",show_by)
        month = 0
        total  = total_by_date (year,month,expenses)

        print("--------The total of expenses by year-------")
        print(f"Your expense in the year {year} : {total}")

    elif show_by == "month/year":
        month = test_show_date("Enter the month: ","month")
        year = test_show_date("Enter year:","year")
        total  = total_by_date (year,month,expenses)

        print("--------The total of expenses by date-------")
        print(f"Your expenses in {year}/{month} : {total}")

test_data = [
    {"name": "Food", "amount": 100.1, "date": date(2026, 10, 5), "note": ""},
    {"name": "Transport", "amount": 50.5, "date": date(2026, 10, 12), "note": "Bus ticket"},
    {"name": "Shopping", "amount": 250.3, "date": date(2026, 11, 2), "note": "New clothes"},
    {"name": "Food", "amount": 150.1, "date": date(2026, 11, 5), "note": "Dinner"},
    {"name": "Entertainment", "amount": 300.67, "date": date(2025, 12, 20), "note": "Movie"},
    {"name": "Transport", "amount": 80.0, "date": date(2025, 8, 15), "note": "Grab"},
]


show_by_category_date(test_data)

# nếu chỉ trả lời tháng thì tự đống tính tháng của năm nay