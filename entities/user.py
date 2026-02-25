from persistance.db import get_connection
from security.crypto import encrypt, decrypt

class User:
    
    def __init__(self, id:int, name:str,curp:str, account:str, password:str):
        
        self.id = id
        self.name = name
        self.curp = curp
        self.account = account
        self.password =  password
        
    
    def insert(name:str, curp:str, account:str, password:str):

            
        
            connection = get_connection()
            
            cursor = connection.cursor()
            
            curp_encrypt = encrypt(curp)
            password_encrypt = encrypt(password)
            
            query = "INSERT INTO users (name, account, password, curp) VALUES (%s,%s,%s,%s);"
            cursor.execute(query, (name, account, password_encrypt, curp_encrypt))
            
            connection.commit()
            
            cursor.close()
            connection.close()
        
    def get_users():
        connection = get_connection()
        cursor = connection.cursor(dictionary=True) #el dictionary hace que retorne un tipo dict
        
        query = "SELECT id, name, curp, account, password FROM users"
        
        cursor.execute(query)
        rows = cursor.fetchall()
        
        return [
            User(id=row["id"], 
                 name=row['name'], 
                 curp=decrypt(row['curp']), 
                 account=row['account'], 
                 password=decrypt(row['password']))
                 for row in rows
        ]
    
    def get_user_by_account(account):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        
        query = "SELECT id, name, curp, account, password FROM users WHERE account = %s"
        
        cursor.execute(query, (account,))
        row = cursor.fetchone()
        
        if row is None:
            return None
        else:
            return User(id=row['id'],
                        name=row['name'],
                        curp=decrypt(row['curp']),
                        account=row['password'],
                        password=decrypt(row['password'])
                        )



def check_account(account):
    connection = get_connection()
    cursor = connection.cursor()
    
    query = "SELECT account FROM users WHERE account = %s"
    
    cursor.execute(query, (account,))
    
    return cursor.fetchone() is None
        


print(__name__)