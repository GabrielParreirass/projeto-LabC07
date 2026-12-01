from mysql.connector import Error
from conexao import get_connection, close_connection


def inserir_sumula(
    relatorio_arbitro,
    publico_pagante,
    renda_total,
    id_partida
):
    conn = get_connection()

    if conn is None:
        return None

    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO SumulaOficial (
                relatorioArbitro,
                publicoPagante,
                rendaTotal,
                idPartida
            )
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (
                relatorio_arbitro,
                publico_pagante,
                renda_total,
                id_partida
            )
        )

        conn.commit()

        return cursor.lastrowid

    except Error as e:
        print(f"Erro ao inserir súmula: {e}")
        conn.rollback()
        return None

    finally:
        close_connection(conn, cursor)


def listar_sumulas():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idSumulaOficial, relatorioArbitro,
                   publicoPagante, rendaTotal, idPartida
            FROM SumulaOficial
            ORDER BY idSumulaOficial
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao listar súmulas: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_sumula_por_id(id_sumula):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idSumulaOficial, relatorioArbitro,
                   publicoPagante, rendaTotal, idPartida
            FROM SumulaOficial
            WHERE idSumulaOficial = %s
        """

        cursor.execute(sql, (id_sumula,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar súmula: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def buscar_sumula_por_partida(id_partida):
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT idSumulaOficial, relatorioArbitro,
                   publicoPagante, rendaTotal, idPartida
            FROM SumulaOficial
            WHERE idPartida = %s
        """

        cursor.execute(sql, (id_partida,))

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar súmula da partida: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def atualizar_sumula(
    id_sumula,
    relatorio_arbitro,
    publico_pagante,
    renda_total,
    id_partida
):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = """
            UPDATE SumulaOficial
            SET relatorioArbitro = %s,
                publicoPagante = %s,
                rendaTotal = %s,
                idPartida = %s
            WHERE idSumulaOficial = %s
        """

        cursor.execute(
            sql,
            (
                relatorio_arbitro,
                publico_pagante,
                renda_total,
                id_partida,
                id_sumula
            )
        )

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao atualizar súmula: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


def remover_sumula(id_sumula):
    conn = get_connection()

    if conn is None:
        return False

    cursor = conn.cursor()

    try:
        sql = """
            DELETE FROM SumulaOficial
            WHERE idSumulaOficial = %s
        """

        cursor.execute(sql, (id_sumula,))

        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Erro ao remover súmula: {e}")
        conn.rollback()
        return False

    finally:
        close_connection(conn, cursor)


if __name__ == "__main__":
    sumulas = listar_sumulas()

    if sumulas:
        for sumula in sumulas:
            print(sumula)
    else:
        print("Nenhuma súmula encontrada.")