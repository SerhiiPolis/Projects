costs_names = ["інтернет", "заправка", "магазин"]
costs = [400, 500, 1000]


def show_menu():
    print("Функціонал:")
    print("\t1. показати всі витрати(лише числа)")
    print("\t2. додати нову витрату")
    print("\t3. показати найбільшу витрату")
    print("\t4. показати відсоток витрат більших за певне число")
    print("\t5. вихід")


def show_costs(costs):
    print("Ваші витрати:")
    for i in range(len(costs_names)):
        print(f"\t{costs_names[i]} -- {costs[i]}грн.")


def add_cost(costs):
    name = input("Назва витрати:")
    costs_names.append(name)
    sum = int(input("Сума витрати:"))
    if sum < 0:
        print("Число має бути додатнім")
        return
    else:
        costs.append(sum)


def show_max_cost(costs):
    for i in range(len(costs)):
        if costs[i] == max(costs):
            print("Найбільша витрата:")
            print(f"\t{costs_names[i]} --- {costs[i]} грн.")


def costs_percent(costs):
    count = 0
    num = int(input("Введіть суму:"))
    for i in range(len(costs)):
        if costs[i] > num:
            count += 1

    percent = count / len(costs) * 100

    print(f"Втират більших за {num} грн. --- {percent:.2f}%")


def main():
    show_menu()

    while True:
        print()
        choice = int(input("Виберіть пункт меню:"))
        if choice == 1:
            show_costs(costs)

        elif choice == 2:
            add_cost(costs)

        elif choice == 3:
            show_max_cost(costs)

        elif choice == 4:
            costs_percent(costs)

        elif choice == 5:
            print("До побачення!")
            break

        else:
            print("Такого пункту не існує!")
            continue


main()
