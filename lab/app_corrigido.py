# Aplicacao de login corrigida com consulta parametrizada

import sqlite3

def login(username, password):
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE users (username TEXT, password TEXT)')
    cursor.execute("INSERT INTO users VALUES ('admin', 'senha123')")
    # CORRIGIDO: consulta parametrizada
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None

if __name__ == '__main__':
    print(login("admin' --", "qualquercoisa"))  # Deve retornar False
    print(login("admin", "senha123"))  # Deve retornar True (login legitimo)