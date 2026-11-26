class Bank:
    def __init__(self):
        self.clients = []

    def add_user(self, user):
        self.clients.append(user)

    def verify_pin(self, client):
        input_pin = input(f"Введите PIN код для клиента {client.name}: ")
        if input_pin == str(client.pin):
            return True
        else:
            print("Ошибка! Неверный PIN код!")
            return False

    def create_user(self):
        name = input("Enter client name: ")
        balance = int(input("Enter client balancce: "))
        id = int(input("Enter client id: "))
        pin = input("Enter client pin: ")
        new_client = Clients(name, balance, id, pin)
        self.clients.append(new_client)
        print("Клиент создан.")

    def deposit(self, amount, id):
        for client in self.clients:
            if client.id == id:
                if self.verify_pin(client):
                    client.balance += amount
                    print(f"Пополнено. новый баланс: {client.balance}")
                return
            print("Клиент с таким ID не найден.")

    def cash(self, amount, id):
        if amount > 10000:
            print("Максимальная сумма достигает 10000!! ")
            return

        for client in self.clients:
            if client.id == id:
                if self.verify_pin(client):
                    if client.balance >= amount:
                        client.balance -= amount
                        print(f"Снято {amount}. Остаток: {client.balance}")
                    else:
                        print("Недостаточно средств.")
                return
            print("Клиент с таким ID не найден.")

    def update_client_name(self, id):
        for client in self.clients:
            if client.id == id:
                if self.verify_pin(client):
                    new_name = input("Enter new client name: ")
                    client.change_name(new_name)
                return
            print("Клиент с таким ID не найден.")


    def all_info(self):
        i = 1
        for client in self.clients:
            print(f"\nClient number: {i}")
            print('User name:', client.name)
            print('User id:', client.id)
            print('User balance:', client.balance)
            i += 1

class Clients:
    def __init__(self, id, balance, name, pin):
        self.id = id
        self.balance = balance
        self.name = name
        self.pin = pin

    def change_name(self,new_name):
        self.name = new_name
        print(f"Вы успешно изменили имя на {new_name}!")

KaspiBank = Bank()

Laura = Clients(1123, 30500, 'Laurikenn', 1111)
Armin = Clients(2234, 12000, 'Mr.Arlert', 7689)

KaspiBank.add_user(Laura)
KaspiBank.add_user(Armin)
KaspiBank.create_user()