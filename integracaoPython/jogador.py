from mysql.connector import Error
from conexao import get_connection, close_connection


def inserir_jogador(
    nome,
    posicao,
    numero_camisa,
    data_nascimento,
    id_equipe,
    id_mentor=None
):
    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO Jogador (
                nome,
                posicao,
                numeroCamisa,
                dataNascimento,
                idEquipe,
                idMentor
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (
                nome,
                posicao,
                numero_camisa,
                data_nascimento,
                id_equipe,
                id_mentor
            )
        )

        conn.commit()

        return cursor.lastrowid

    except Error as e:
        print(f"Erro ao inserir jogador: {e}")
        conn.rollback()
        return None

    finally:
        close_connection(conn, cursor)


def listar_jogadores():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idJogador, nome, posicao, numeroCamisa,
                   dataNascimento, idEquipe, idMentor
            FROM Jogador
            ORDER BY idJogador
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao listar jogadores: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_jogador_por_id(id_jogador):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idJogador, nome, posicao, numeroCamisa,
                   dataNascimento, idEquipe, idMentor
            FROM Jogador
            WHERE idJogador = %s
        """

        cursor.execute(sql, (id_jogador,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar jogador: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_jogadores_por_equipe(id_equipe):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idJogador, nome, posicao, numeroCamisa,
                   dataNascimento, idEquipe, idMentor
            FROM Jogador
            WHERE idEquipe = %s
            ORDER BY numeroCamisa
        """

        cursor.execute(sql, (id_equipe,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar jogadores da equipe: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def atualizar_jogador(
    id_jogador,
    nome,
    posicao,
    numero_camisa,
    data_nascimento,
    id_equipe,
    id_mentor=None
):
    if id_mentor is not None and id_mentor == id_jogador:
        print("Um jogador não pode ser mentor de si mesmo.")
        return False

    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = """
            UPDATE Jogador
            SET nome = %s,
                posicao = %s,
                numeroCamisa = %s,
                dataNascimento = %s,
                idEquipe = %s,
                idMentor = %s
            WHERE idJogador = %s
        """

        cursor.execute(
            sql,
            (
                nome,
                posicao,
                numero_camisa,
                data_nascimento,
                id_equipe,
                id_mentor,
                id_jogador
            )
        )

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao atualizar jogador: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


def remover_jogador(id_jogador):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = "DELETE FROM Jogador WHERE idJogador = %s"

        cursor.execute(sql, (id_jogador,))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao remover jogador: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


if __name__ == "__main__":
    jogadores = listar_jogadores()

    if jogadores:
        for jogador in jogadores:
            print(jogador)
    else:
        print("Nenhum jogador encontrado.")