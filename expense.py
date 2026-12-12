import os
import json
from datetime import date,datetime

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
            exp = []              
    return exp
                
def pause():
    input("\nНажмите Enter...")

def main_menu():
    print("Главное меню:\n")
    print("1) Добавить расход")
    print("2) Удалить расход")
    print("3) Показать расходы")
    print("4) Расходы за месяц")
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
    expenses={"date": str(date.today()), "category": name, "amount": price}
    exp.append(expenses)
    print("Добавлено")

def remove_expense(exp):
    if not exp:
        print("У вас нет расходов")
        return
    print("Выберите расход:")
    show_expenses(exp)
    try:
        b=int(input())
    except ValueError:
        print("Введите целое число")
        return
    lena=len(exp)
    if 1<=  b <= lena:
        exp.pop(b-1)
        print("Удалено")
    else:
        print("Данного значения нет в списке")

def show_expenses(exp):
    if not exp:
        print("Расходов пока нет")
        return
    for i, e in enumerate(exp,1):
        print(i,")",e["date"], e["category"],e["amount"],"руб")
    total = sum(a["amount"] for a in exp)
    print("Итоговая сумма: ", total,"руб")

def month_total(exp):
    moth = date.today().strftime("%Y-%m")
    total = sum(e["amount"] for e in exp if e["date"].startswith(moth))
    print("Расход за месяц: ", total, "руб")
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
    elif choice == "4":
        month_total(expenses)   
    else:
        print("Нет такого пункта")
    pause()    