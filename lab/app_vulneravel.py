# Aplicacao de login vulneravel a SQL Injection (laboratorio educacional)

import sqlite3

def login(username, password):
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE users (username TEXT, password TEXT)')
    cursor.execute("INSERT INTO users VALUES ('admin', 'senha123')")
    # VULNERAVEL: consulta montada por concatenacao de string
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result is not None

if __name__ == '__main__':
    # Payload de teste: admin' --
    print(login("admin' --", "qualquercoisa"))  # Deve retornar True na versao vulneravel