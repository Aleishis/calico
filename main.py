from entities.user import User, check_account
from getpass import getpass

def register_user():
    name = input("Nombre: ")
    account = input("Cuenta: ")

    
    if check_account(account):
        curp = input("CURP: ")
        password = getpass("Password: ")
        User.insert(name, curp, account, password)
        return "Registrado correctamente"
    return "El usuario ya existe, no se pudo registrar"

def view_users():
    users = User.get_users()
    
    for user in users:
        print(f"-----------------------")
        print(f"Nombre: {user.name}")
        print(f"Cuenta: {user.account}")
        print(f"Curp: {user.curp}")
        print(f"Password: {user.password}")
        

def login():
    account = input("Cuenta: ")
    password = getpass("Password: ")
    
    user = User.get_user_by_account(account)
    
    if user and user.password == password:
        return True
    return False

    #return user and user.password == password

def main():
    print("Inicio de sesion")
    
    if login():
        
        print("Seleccione una opcion del menu")
        print("1.- Registrar un usuario")
        print("2.- Consultar usuarios")
        option = int(input())
        
        if option == 1:
            print(register_user())
        elif option == 2:
            view_users()
    else:
        print("Credenciales no validas")

if __name__ == "__main__":
    main()