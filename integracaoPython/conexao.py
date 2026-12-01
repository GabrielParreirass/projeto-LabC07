import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "root",
    "database": "campeonato_futebol"
}

def get_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            return connection

    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")

    return None


def close_connection(connection, cursor=None):
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()


if __name__ == "__main__":
    conn = get_connection()

    if conn is not None:
        print("Conexão com o banco realizada com sucesso")
        close_connection(conn)