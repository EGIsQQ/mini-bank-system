class Client: 
    _id_counter = 1
    def __init__(self, name):
        self.name = name
        self.id = Client._id_counter
        Client._id_counter += 1

    def __str__(self):
        return f'{self.name} - {self.id}'
    
class Account: 
    _account_counter = 1000
    def __init__(self, client):
        self.client = client
        self.balance = 0
        self.account_id = Account._account_counter
        Account._account_counter += 1
    
    def show_info(self):
        return f'Account {self.account_id} | Owner {self.client.name} | Balance {self.balance}'

    def deposit(self, amount):
        self.balance += amount
        print(f'Баланс пополнен на сумму: {amount}')

    def withdraw(self, amount): 
        if amount > self.balance:
            print('Недостаточно средств')
            return
        self.balance -= amount
        print(f'Ваш баланс составляет {self.balance} рублей')

    
class Bank: 
    def __init__(self):
        self.clients_accounts = {}

    def add_client(self, name):
        client = Client(name)
        self.clients_accounts[client] = []
        print(f'Создан пользователь {client.name} с ID {client.id}')
        return client
    
    def create_account(self, client):
        if client not in self.clients_accounts:
            print('Клиент не найден')
            return None
        account = Account(client)
        self.clients_accounts[client].append(account)
        print(f'Аккаунт с ID {account.account_id} создан')
        return account
    
    def transfer(self, from_account, target_account, amount):
        if from_account.balance < amount: 
            print('Недостаточно средств')
            return 
        from_account.balance -= amount
        target_account.balance += amount
        print(f'{amount} переведено на {target_account.account_id}')

