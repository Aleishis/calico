from entities.user import User, check_account
from getpass import getpass

def register_user():
    name = input("Nombre: ")
    account = input("Cuenta: ")

    
    if check_account(account):
        curp = input("CURP: ")
        password = getpass("Password: ")
        User.insert(name, curp, account, password)
        print("Registrado correctamente")
    else:
        print("El usuario ya existe, no se pudo registrar")

def view_users():
    users = User.get_users()
    
    for user in users:
        print(f"-----------------------")
        print(f"Nombre: {user.name}")
        print(f"Cuenta: {user.account}")
        print(f"Curp: {user.curp}")
        print(f"Password: {user.password}")
        
def view_cards():
    cards = User.get_cards()
    
    for card in cards:
        print(f"-----------------------")
        print(f"Banco: {card.bank}")
        print(f"Numero de Tarjeta: {card.card_number}")
        print(f"Tipo: {card.payment_type}")

def login():
    account = input("Cuenta: ")
    password = getpass("Password: ")
    
    user = User.get_user_by_account(account)
    
    if user and user.password == password:
        return [user.id, True]
    return False

    #return user and user.password == password

def main():
    print("Inicio de sesion")
    
    ingreso = login()
    response = ingreso[1]
    user = ingreso[0]
    
    if ingreso[1]:
        
        print("Seleccione una opcion del menu")
        print("1.- Registrar un usuario")
        print("2.- Consultar usuarios")
        print("3.- Agregar metodo de pago")
        print("4.- Consultar metodos de pago")
        option = int(input())
        
        if option == 1:
            (register_user())
        elif option == 2:
            view_users()
        elif option == 3:
            
            card_number = input("Ingrese el numero de tarjeta: ")
            bank = input("Ingrse el banco de la tarjeta: ")
            
            print("Tipo de tarjeta")
            print("1.- Debito")
            print("2.- Credito")
            payment_type = int(input("Ingrese el tipo de tarjeta: "))
            
            User.link_card(card_number, user, bank, payment_type)
        elif option == 4:
            User.get_cards(user) #No funciona :c
    else:
        print("Credenciales no validas")

if __name__ == "__main__":
    main()