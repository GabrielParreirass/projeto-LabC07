from mysql.connector import Error
from conexao import get_connection, close_connection


def inserir_partida(
    data_hora,
    rodada,
    id_mandante,
    id_visitante,
    id_estadio
):
    if id_mandante == id_visitante:
        print("Mandante e visitante devem ser equipes diferentes.")
        return None

    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO Partida (
                dataHora,
                rodada,
                id_mandante,
                id_visitante,
                idEstadio
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (data_hora, rodada, id_mandante, id_visitante, id_estadio)
        )

        conn.commit()

        return cursor.lastrowid

    except Error as e:
        print(f"Erro ao inserir partida: {e}")
        conn.rollback()
        return None

    finally:
        close_connection(conn, cursor)


def listar_partidas():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idPartida, dataHora, rodada,
                   id_mandante, id_visitante, idEstadio
            FROM Partida
            ORDER BY dataHora, idPartida
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao listar partidas: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_partida_por_id(id_partida):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idPartida, dataHora, rodada,
                   id_mandante, id_visitante, idEstadio
            FROM Partida
            WHERE idPartida = %s
        """

        cursor.execute(sql, (id_partida,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar partida: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_partidas_por_rodada(rodada):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idPartida, dataHora, rodada,
                   id_mandante, id_visitante, idEstadio
            FROM Partida
            WHERE rodada = %s
            ORDER BY dataHora, idPartida
        """

        cursor.execute(sql, (rodada,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar partidas da rodada: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def atualizar_partida(
    id_partida,
    data_hora,
    rodada,
    id_mandante,
    id_visitante,
    id_estadio
):
    if id_mandante == id_visitante:
        print("Mandante e visitante devem ser equipes diferentes.")
        return False

    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = """
            UPDATE Partida
            SET dataHora = %s,
                rodada = %s,
                id_mandante = %s,
                id_visitante = %s,
                idEstadio = %s
            WHERE idPartida = %s
        """

        cursor.execute(
            sql,
            (
                data_hora,
                rodada,
                id_mandante,
                id_visitante,
                id_estadio,
                id_partida
            )
        )

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao atualizar partida: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


def remover_partida(id_partida):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = "DELETE FROM Partida WHERE idPartida = %s"

        cursor.execute(sql, (id_partida,))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao remover partida: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


if __name__ == "__main__":
    partidas = listar_partidas()

    if partidas:
        for partida in partidas:
            print(partida)
    else:
        print("Nenhuma partida encontrada.")