from mysql.connector import Error
from conexao import get_connection, close_connection


def listar_estadios():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = "SELECT idEstadio, nome, capacidade, cidade FROM Estadio ORDER BY idEstadio"

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao listar estádios: {e}")
        return []

    finally:
        close_connection(conn, cursor)

def buscar_estadio_por_id(id_estadio):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEstadio, nome, capacidade, cidade
            FROM Estadio
            WHERE idEstadio = %s
        """

        cursor.execute(sql, (id_estadio,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar estádio: {e}")
        return []

    finally:
        close_connection(conn, cursor)

def inserir_estadio(nome, capacidade, cidade):
    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO Estadio (nome, capacidade, cidade)
            VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nome, capacidade, cidade))

        conn.commit()

        return cursor.lastrowid

    except Error as e:
        print(f"Erro ao inserir estádio: {e}")
        conn.rollback()
        return None

    finally:
        close_connection(conn, cursor)

def atualizar_capacidade_estadio(id_estadio, nova_capacidade):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = """
            UPDATE Estadio
            SET capacidade = %s
            WHERE idEstadio = %s
        """

        cursor.execute(sql, (nova_capacidade, id_estadio))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao atualizar estádio: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)

def remover_estadio(id_estadio):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = "DELETE FROM Estadio WHERE idEstadio = %s"

        cursor.execute(sql, (id_estadio,))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao remover estádio: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)

if __name__ == "__main__":
    id_estadio = int(input("ID do estádio que deseja excluir: "))

    resultado = buscar_estadio_por_id(id_estadio)

    if resultado:
        for estadio in resultado:
            print(estadio)

        confirmacao = input("Confirma a exclusão? (s/n): ")

        if confirmacao.lower() == "s":
            removido = remover_estadio(id_estadio)

            if removido:
                print("Estádio removido com sucesso.")
                print("Busca após exclusão:")
                print(buscar_estadio_por_id(id_estadio))
            else:
                print("Não foi possível remover o estádio.")
        else:
            print("Exclusão cancelada.")
    else:
        print("Nenhum estádio encontrado.")