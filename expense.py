mport os
import json

def save_data(exp):
    with open("expenses.json", "w",encoding="utf-8") as f:
        json.dump(exp,f,ensure_ascii=False)
def clear():
    os.system("clear")

def load_data():
    try:
        with open("expenses.json","r",encoding="utf-8") as f:
            exp=json.load(f)
    except FileNotFoundError:
            exp = {}              
    return exp
                
def pause():
    input("\nНажмите Enter...")

def main_menu():
    print("Главное меню:\n")
    print("1) Добавить расход")
    print("2) Удалить расход")
    print("3) Показать расходы")
    print("\n0) Выход из приложения")

def read_name():
    return input("Название расхода: ").strip().capitalize()

def add_expense(exp):
    name = read_name()
    if not name:
        print("Название не может быть пустым")
        return
    try:
        price = int(input("Сумма: "))
    except ValueError:
        print("Сумма должна быть целым числом")
        return
    if price <= 0:
        print("Сумма должна быть больше нуля")
        return
    exp[name] = exp.get(name, 0) + price
    print("Добавлено")

def remove_expense(exp):
    name = read_name()
    if name in exp:
        exp.pop(name)
        print("Удалено")
    else:
        print("Такого расхода нет")

def show_expenses(exp):
    if not exp:
        print("Расходов пока нет")
        return
    for name, value in exp.items():
        print(name, "-", value)
    print("Итого:", sum(exp.values()))

expenses = load_data()
while True:
    clear()
    main_menu()
    choice = input().strip()
    clear()
    if choice == "0":
        break
    elif choice == "1":
        add_expense(expenses)
        save_data(expenses)
    elif choice == "2":
        remove_expense(expenses)
        save_data(expenses)
    elif choice == "3":
        show_expenses(expenses)
        
    else:
        print("Нет такого пункта")
    pause()    