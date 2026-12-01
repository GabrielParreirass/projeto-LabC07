from mysql.connector import Error
from conexao import get_connection, close_connection


def jogador_pertence_a_partida(cursor, id_partida, id_jogador):
    sql = """
        SELECT j.idJogador
        FROM Jogador j
        JOIN Partida p
            ON (
                j.idEquipe = p.id_mandante
                OR j.idEquipe = p.id_visitante
            )
        WHERE p.idPartida = %s
          AND j.idJogador = %s
    """

    cursor.execute(sql, (id_partida, id_jogador))

    return cursor.fetchone() is not None


def inserir_escalacao(
    id_partida,
    id_jogador,
    titular,
    minutos_jogados,
    gols_marcados,
    cartoes_tomados
):
    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:
        if not jogador_pertence_a_partida(
            cursor, id_partida, id_jogador
        ):
            print(
                "O jogador deve pertencer a uma das equipes da partida. "
                "Confira os IDs informados."
            )
            conn.rollback()
            return None

        sql = """
            INSERT INTO Escalacao (
                idPartida,
                idJogador,
                titular,
                minutosJogados,
                golsMarcados,
                cartoesTomados
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (
                id_partida,
                id_jogador,
                titular,
                minutos_jogados,
                gols_marcados,
                cartoes_tomados
            )
        )

        conn.commit()

        return cursor.lastrowid

    except Error as e:
        print(f"Erro ao inserir escalação: {e}")
        conn.rollback()
        return None

    finally:
        close_connection(conn, cursor)


def listar_escalacoes():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEscalacao, idPartida, idJogador,
                   titular, minutosJogados,
                   golsMarcados, cartoesTomados
            FROM Escalacao
            ORDER BY idPartida, idJogador
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao listar escalações: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_escalacao_por_id(id_escalacao):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEscalacao, idPartida, idJogador,
                   titular, minutosJogados,
                   golsMarcados, cartoesTomados
            FROM Escalacao
            WHERE idEscalacao = %s
        """

        cursor.execute(sql, (id_escalacao,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar escalação: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_escalacoes_por_partida(id_partida):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idEscalacao, idPartida, idJogador,
                   titular, minutosJogados,
                   golsMarcados, cartoesTomados
            FROM Escalacao
            WHERE idPartida = %s
            ORDER BY idJogador
        """

        cursor.execute(sql, (id_partida,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar escalações da partida: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def atualizar_escalacao(
    id_escalacao,
    id_partida,
    id_jogador,
    titular,
    minutos_jogados,
    gols_marcados,
    cartoes_tomados
):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        if not jogador_pertence_a_partida(
            cursor, id_partida, id_jogador
        ):
            print(
                "O jogador deve pertencer a uma das equipes da partida. "
                "Confira os IDs informados."
            )
            conn.rollback()
            return False

        sql = """
            UPDATE Escalacao
            SET idPartida = %s,
                idJogador = %s,
                titular = %s,
                minutosJogados = %s,
                golsMarcados = %s,
                cartoesTomados = %s
            WHERE idEscalacao = %s
        """

        cursor.execute(
            sql,
            (
                id_partida,
                id_jogador,
                titular,
                minutos_jogados,
                gols_marcados,
                cartoes_tomados,
                id_escalacao
            )
        )

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao atualizar escalação: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


def remover_escalacao(id_escalacao):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = "DELETE FROM Escalacao WHERE idEscalacao = %s"

        cursor.execute(sql, (id_escalacao,))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao remover escalação: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


if __name__ == "__main__":
    escalacoes = listar_escalacoes()

    if escalacoes:
        for escalacao in escalacoes:
            print(escalacao)
    else:
        print("Nenhuma escalação encontrada.")