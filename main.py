def show_menu():
    print("\n========== МЕНЮ ==========")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")
    print("==========================")

def main():
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            print("Выбран ввод размера массива.")
        elif choice == "2":
            print("Выбрано создание массива.")
        elif choice == "3":
            print("Выбран просмотр массива.")
        elif choice == "4":
            print("Выбрано выполнение функций.")
        elif choice == "5":
            print("Программа завершена.")
            break
        else:
            print("Ошибка! Выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()
