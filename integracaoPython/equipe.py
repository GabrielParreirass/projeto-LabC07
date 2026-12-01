from mysql.connector import Error
from conexao import get_connection, close_connection


def inserir_equipe(nome, cidade_origem, data_fundacao):
    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO Equipe (nome, cidadeOrigem, data_fundacao)
            VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nome, cidade_origem, data_fundacao))

        conn.commit()

        return cursor.lastrowid

    except Error as e:
        print(f"Erro ao inserir equipe: {e}")
        conn.rollback()
        return None

    finally:
        close_connection(conn, cursor)


def listar_equipes():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEquipe, nome, cidadeOrigem, data_fundacao
            FROM Equipe
            ORDER BY idEquipe
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao listar equipes: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_equipe_por_id(id_equipe):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEquipe, nome, cidadeOrigem, data_fundacao
            FROM Equipe
            WHERE idEquipe = %s
        """

        cursor.execute(sql, (id_equipe,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar equipe: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_equipe_por_nome(nome):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEquipe, nome, cidadeOrigem, data_fundacao
            FROM Equipe
            WHERE nome = %s
            ORDER BY idEquipe
        """

        cursor.execute(sql, (nome,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar equipe: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def atualizar_equipe(id_equipe, nome, cidade_origem, data_fundacao):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = """
            UPDATE Equipe
            SET nome = %s,
                cidadeOrigem = %s,
                data_fundacao = %s
            WHERE idEquipe = %s
        """

        cursor.execute(
            sql,
            (nome, cidade_origem, data_fundacao, id_equipe)
        )

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao atualizar equipe: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


def remover_equipe(id_equipe):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = "DELETE FROM Equipe WHERE idEquipe = %s"

        cursor.execute(sql, (id_equipe,))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao remover equipe: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


if __name__ == "__main__":
    equipes = listar_equipes()

    if equipes:
        for equipe in equipes:
            print(equipe)
    else:
        print("Nenhuma equipe encontrada.")