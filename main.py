from bank import Bank, Client, Account  # импортируем классы из bank.py

def main():
    # Создаём банк
    bank = Bank()

    # Добавляем клиентов
    alice = bank.add_client("Alice")
    bob = bank.add_client("Bob")

    # Создаём счета для клиентов
    alice_acc = bank.create_account(alice)
    bob_acc = bank.create_account(bob)

    # Делаем депозиты
    alice_acc.deposit(1000)
    bob_acc.deposit(500)

    # Перевод между счетами
    bank.transfer(alice_acc, bob_acc, 300)

    # Показываем информацию по счетам
    print("\nСчета Bob:")
    print(bob_acc.show_info())

    print("\nСчета Alice:")
    print(alice_acc.show_info())

if __name__ == "__main__":
    main()