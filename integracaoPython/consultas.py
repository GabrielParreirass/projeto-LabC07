from mysql.connector import Error
from conexao import get_connection, close_connection


def consultar_partidas_sumulas():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT p.idPartida,
                   p.dataHora,
                   s.relatorioArbitro,
                   s.publicoPagante,
                   s.rendaTotal
            FROM Partida p
            JOIN SumulaOficial s
                ON s.idPartida = p.idPartida
            ORDER BY p.dataHora, p.idPartida
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao consultar partidas e súmulas: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def consultar_equipes_jogadores():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT e.nome AS equipe,
                   j.nome AS jogador,
                   j.posicao,
                   j.numeroCamisa
            FROM Equipe e
            JOIN Jogador j
                ON j.idEquipe = e.idEquipe
            ORDER BY e.nome, j.numeroCamisa
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao consultar equipes e jogadores: {e}")
        return []

    finally:
        close_connection(conn, cursor)


def consultar_jogadores_partidas():
    conn = get_connection()

    if conn is None:
        return []

    cursor = conn.cursor()

    try:
        sql = """
            SELECT p.idPartida,
                   p.dataHora,
                   j.nome AS jogador,
                   e.nome AS equipe,
                   es.titular,
                   es.minutosJogados,
                   es.golsMarcados,
                   es.cartoesTomados
            FROM Partida p
            JOIN Escalacao es
                ON es.idPartida = p.idPartida
            JOIN Jogador j
                ON j.idJogador = es.idJogador
            JOIN Equipe e
                ON e.idEquipe = j.idEquipe
            ORDER BY p.idPartida, j.nome
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao consultar jogadores nas partidas: {e}")
        return []

    finally:
        close_connection(conn, cursor)


if __name__ == "__main__":
    print("\nPARTIDAS E SÚMULAS — 1:1")
    for registro in consultar_partidas_sumulas():
        print(registro)

    print("\nEQUIPES E JOGADORES — 1:N")
    for registro in consultar_equipes_jogadores():
        print(registro)

    print("\nJOGADORES NAS PARTIDAS — N:M")
    for registro in consultar_jogadores_partidas():
        print(registro)