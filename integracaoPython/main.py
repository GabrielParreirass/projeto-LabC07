from datetime import date

from estadio import (
    listar_estadios,
    buscar_estadio_por_id,
    inserir_estadio,
    atualizar_capacidade_estadio,
    remover_estadio
)

from equipe import (
    listar_equipes,
    buscar_equipe_por_id,
    buscar_equipe_por_nome,
    inserir_equipe,
    atualizar_equipe,
    remover_equipe
)

from jogador import (
    listar_jogadores,
    buscar_jogador_por_id,
    buscar_jogadores_por_equipe,
    inserir_jogador,
    atualizar_jogador,
    remover_jogador
)

from partida import (
    listar_partidas,
    buscar_partida_por_id,
    buscar_partidas_por_rodada,
    inserir_partida,
    atualizar_partida,
    remover_partida
)

from sumula import (
    listar_sumulas,
    buscar_sumula_por_id,
    buscar_sumula_por_partida,
    inserir_sumula,
    atualizar_sumula,
    remover_sumula
)

from escalacao import (
    listar_escalacoes,
    buscar_escalacao_por_id,
    buscar_escalacoes_por_partida,
    inserir_escalacao,
    atualizar_escalacao,
    remover_escalacao
)

from decimal import Decimal, InvalidOperation

from datetime import date, datetime

from consultas import (
    consultar_partidas_sumulas,
    consultar_equipes_jogadores,
    consultar_jogadores_partidas
)

# FUNÇÕES AUXILIARES

def mostrar_registros(registros):
    if not registros:
        print("Nenhum registro encontrado.")
        return

    for registro in registros:
        print(registro)


def ler_texto(mensagem):
    texto = input(mensagem).strip()

    if not texto:
        raise ValueError("O campo não pode ficar vazio.")

    return texto


def ler_inteiro_positivo(mensagem):
    try:
        numero = int(input(mensagem))
    except ValueError:
        raise ValueError("Informe um número inteiro.")

    if numero <= 0:
        raise ValueError("O número deve ser maior que zero.")

    return numero


def ler_data(mensagem):
    texto = input(mensagem).strip()

    try:
        data = date.fromisoformat(texto)

        if len(texto) != 10 or data.year < 1000:
            raise ValueError()

        return data.isoformat()

    except ValueError:
        raise ValueError("Informe uma data válida no formato AAAA-MM-DD.")

def ler_id_opcional(mensagem):
    texto = input(mensagem).strip()

    if texto == "":
        return None

    try:
        identificador = int(texto)
    except ValueError:
        raise ValueError("Informe um ID inteiro ou deixe vazio.")

    if identificador <= 0:
        raise ValueError("O ID deve ser maior que zero.")

    return identificador

def ler_data_hora(mensagem):
    texto = input(mensagem).strip()

    try:
        data_hora = datetime.strptime(texto, "%Y-%m-%d %H:%M:%S")

        if data_hora.year < 1000:
            raise ValueError()

        return data_hora.strftime("%Y-%m-%d %H:%M:%S")

    except ValueError:
        raise ValueError(
            "Informe data e hora válidas no formato AAAA-MM-DD HH:MM:SS."
        )

def ler_inteiro_nao_negativo(mensagem):
    try:
        numero = int(input(mensagem))
    except ValueError:
        raise ValueError("Informe um número inteiro.")

    if numero < 0:
        raise ValueError("O número não pode ser negativo.")

    return numero

def ler_valor_monetario(mensagem):
    texto = input(mensagem).strip().replace(",", ".")

    try:
        valor = Decimal(texto)
    except InvalidOperation:
        raise ValueError("Informe um valor monetário válido.")

    if not valor.is_finite() or valor < 0:
        raise ValueError("O valor deve ser finito e não negativo.")

    if valor > Decimal("9999999999.99"):
        raise ValueError("O valor ultrapassa o limite da coluna.")

    if valor.as_tuple().exponent < -2:
        raise ValueError("Informe no máximo duas casas decimais.")

    return valor

# OPERAÇÕES DE ESTÁDIO

def opcao_listar_estadios():
    mostrar_registros(listar_estadios())


def opcao_buscar_estadio():
    id_estadio = ler_inteiro_positivo("ID do estádio: ")

    mostrar_registros(buscar_estadio_por_id(id_estadio))


def opcao_inserir_estadio():
    nome = ler_texto("Nome do estádio: ")
    capacidade = ler_inteiro_positivo("Capacidade: ")
    cidade = ler_texto("Cidade: ")

    id_criado = inserir_estadio(nome, capacidade, cidade)

    if id_criado is not None:
        print(f"Estádio cadastrado com sucesso. ID: {id_criado}")
    else:
        print("Não foi possível cadastrar o estádio.")


def opcao_atualizar_estadio():
    id_estadio = ler_inteiro_positivo("ID do estádio: ")

    estadios = buscar_estadio_por_id(id_estadio)

    if not estadios:
        print("Nenhum estádio encontrado.")
        return

    mostrar_registros(estadios)

    capacidade = ler_inteiro_positivo("Nova capacidade: ")

    atualizado = atualizar_capacidade_estadio(
        id_estadio,
        capacidade
    )

    if atualizado:
        print("Capacidade atualizada com sucesso.")
    else:
        print("Nenhuma alteração realizada.")


def opcao_remover_estadio():
    id_estadio = ler_inteiro_positivo("ID do estádio: ")

    estadios = buscar_estadio_por_id(id_estadio)

    if not estadios:
        print("Nenhum estádio encontrado.")
        return

    mostrar_registros(estadios)

    confirmacao = input("Confirma a exclusão? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    if remover_estadio(id_estadio):
        print("Estádio removido com sucesso.")
    else:
        print("Não foi possível remover o estádio.")


# OPERAÇÕES DE EQUIPE

def opcao_listar_equipes():
    mostrar_registros(listar_equipes())


def opcao_buscar_equipe_id():
    id_equipe = ler_inteiro_positivo("ID da equipe: ")

    mostrar_registros(buscar_equipe_por_id(id_equipe))


def opcao_buscar_equipe_nome():
    nome = ler_texto("Nome completo da equipe: ")

    mostrar_registros(buscar_equipe_por_nome(nome))


def opcao_inserir_equipe():
    nome = ler_texto("Nome da equipe: ")
    cidade = ler_texto("Cidade de origem: ")
    fundacao = ler_data("Data de fundação (AAAA-MM-DD): ")

    id_criado = inserir_equipe(nome, cidade, fundacao)

    if id_criado is not None:
        print(f"Equipe cadastrada com sucesso. ID: {id_criado}")
    else:
        print("Não foi possível cadastrar a equipe.")


def opcao_atualizar_equipe():
    id_equipe = ler_inteiro_positivo("ID da equipe: ")

    equipes = buscar_equipe_por_id(id_equipe)

    if not equipes:
        print("Nenhuma equipe encontrada.")
        return

    mostrar_registros(equipes)

    print("Informe os três valores que a equipe deverá ter.")

    nome = ler_texto("Nome: ")
    cidade = ler_texto("Cidade de origem: ")
    fundacao = ler_data("Data de fundação (AAAA-MM-DD): ")

    atualizado = atualizar_equipe(
        id_equipe,
        nome,
        cidade,
        fundacao
    )

    if atualizado:
        print("Equipe atualizada com sucesso.")
    else:
        print("Nenhuma alteração realizada.")


def opcao_remover_equipe():
    id_equipe = ler_inteiro_positivo("ID da equipe: ")

    equipes = buscar_equipe_por_id(id_equipe)

    if not equipes:
        print("Nenhuma equipe encontrada.")
        return

    mostrar_registros(equipes)

    confirmacao = input("Confirma a exclusão? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    if remover_equipe(id_equipe):
        print("Equipe removida com sucesso.")
    else:
        print("Não foi possível remover a equipe.")

# OPERAÇÕES DE JOGADOR

def opcao_listar_jogadores():
    mostrar_registros(listar_jogadores())


def opcao_buscar_jogador():
    id_jogador = ler_inteiro_positivo("ID do jogador: ")

    mostrar_registros(buscar_jogador_por_id(id_jogador))


def opcao_buscar_jogadores_equipe():
    id_equipe = ler_inteiro_positivo("ID da equipe: ")

    mostrar_registros(buscar_jogadores_por_equipe(id_equipe))


def ler_dados_jogador():
    nome = ler_texto("Nome do jogador: ")
    posicao = ler_texto("Posição: ")
    numero_camisa = ler_inteiro_positivo("Número da camisa: ")

    if numero_camisa > 99:
        raise ValueError("O número da camisa deve estar entre 1 e 99.")

    nascimento = ler_data("Data de nascimento (AAAA-MM-DD): ")

    print("\nEquipes disponíveis:")
    mostrar_registros(listar_equipes())

    id_equipe = ler_inteiro_positivo("ID da equipe: ")

    if not buscar_equipe_por_id(id_equipe):
        raise ValueError("Equipe não encontrada.")

    id_mentor = ler_id_opcional(
        "ID do mentor (Enter para deixar sem mentor): "
    )

    if id_mentor is not None:
        if not buscar_jogador_por_id(id_mentor):
            raise ValueError("Mentor não encontrado.")

    return (
        nome,
        posicao,
        numero_camisa,
        nascimento,
        id_equipe,
        id_mentor
    )


def opcao_inserir_jogador():
    dados = ler_dados_jogador()

    id_criado = inserir_jogador(*dados)

    if id_criado is not None:
        print(f"Jogador cadastrado com sucesso. ID: {id_criado}")
    else:
        print("Não foi possível cadastrar o jogador.")


def opcao_atualizar_jogador():
    id_jogador = ler_inteiro_positivo("ID do jogador: ")

    jogadores = buscar_jogador_por_id(id_jogador)

    if not jogadores:
        print("Nenhum jogador encontrado.")
        return

    mostrar_registros(jogadores)

    print("\nInforme todos os valores que o jogador deverá ter.")
    print("Deixar o mentor vazio removerá o mentor atual.")

    dados = ler_dados_jogador()

    atualizado = atualizar_jogador(id_jogador, *dados)

    if atualizado:
        print("Jogador atualizado com sucesso.")
    else:
        print("Nenhuma alteração realizada.")

def opcao_remover_jogador():
    id_jogador = ler_inteiro_positivo("ID do jogador: ")

    jogadores = buscar_jogador_por_id(id_jogador)

    if not jogadores:
        print("Nenhum jogador encontrado.")
        return

    mostrar_registros(jogadores)

    confirmacao = input("Confirma a exclusão? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    if remover_jogador(id_jogador):
        print("Jogador removido com sucesso.")
    else:
        print("Não foi possível remover o jogador.")

def ler_data_hora(mensagem):
    texto = input(mensagem).strip()

    try:
        data_hora = datetime.strptime(texto, "%Y-%m-%d %H:%M:%S")

        if data_hora.year < 1000:
            raise ValueError()

        return data_hora.strftime("%Y-%m-%d %H:%M:%S")

    except ValueError:
        raise ValueError(
            "Informe data e hora válidas no formato AAAA-MM-DD HH:MM:SS."
        )

# OPERAÇÕES DE PARTIDA

def opcao_listar_partidas():
    mostrar_registros(listar_partidas())


def opcao_buscar_partida():
    id_partida = ler_inteiro_positivo("ID da partida: ")

    mostrar_registros(buscar_partida_por_id(id_partida))


def opcao_buscar_partidas_rodada():
    rodada = ler_inteiro_positivo("Rodada: ")

    mostrar_registros(buscar_partidas_por_rodada(rodada))


def ler_dados_partida():
    data_hora = ler_data_hora(
        "Data e hora (AAAA-MM-DD HH:MM:SS): "
    )

    rodada = ler_inteiro_positivo("Rodada: ")

    print("\nEquipes disponíveis:")
    mostrar_registros(listar_equipes())

    id_mandante = ler_inteiro_positivo("ID da equipe mandante: ")
    id_visitante = ler_inteiro_positivo("ID da equipe visitante: ")

    if id_mandante == id_visitante:
        raise ValueError(
            "Mandante e visitante devem ser equipes diferentes."
        )

    if not buscar_equipe_por_id(id_mandante):
        raise ValueError("Equipe mandante não encontrada.")

    if not buscar_equipe_por_id(id_visitante):
        raise ValueError("Equipe visitante não encontrada.")

    print("\nEstádios disponíveis:")
    mostrar_registros(listar_estadios())

    id_estadio = ler_inteiro_positivo("ID do estádio: ")

    if not buscar_estadio_por_id(id_estadio):
        raise ValueError("Estádio não encontrado.")

    return (
        data_hora,
        rodada,
        id_mandante,
        id_visitante,
        id_estadio
    )


def opcao_inserir_partida():
    dados = ler_dados_partida()

    id_criado = inserir_partida(*dados)

    if id_criado is not None:
        print(f"Partida cadastrada com sucesso. ID: {id_criado}")
    else:
        print("Não foi possível cadastrar a partida.")


def opcao_atualizar_partida():
    id_partida = ler_inteiro_positivo("ID da partida: ")

    partidas = buscar_partida_por_id(id_partida)

    if not partidas:
        print("Nenhuma partida encontrada.")
        return

    mostrar_registros(partidas)

    print("\nInforme todos os valores que a partida deverá ter.")

    dados = ler_dados_partida()

    atualizado = atualizar_partida(id_partida, *dados)

    if atualizado:
        print("Partida atualizada com sucesso.")
    else:
        print("Nenhuma alteração realizada.")


def opcao_remover_partida():
    id_partida = ler_inteiro_positivo("ID da partida: ")

    partidas = buscar_partida_por_id(id_partida)

    if not partidas:
        print("Nenhuma partida encontrada.")
        return

    mostrar_registros(partidas)

    print(
        "\nA exclusão também removerá a súmula e as escalações "
        "vinculadas a esta partida."
    )

    confirmacao = input("Confirma a exclusão? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    if remover_partida(id_partida):
        print("Partida removida com sucesso.")
    else:
        print("Não foi possível remover a partida.")

# OPERAÇÕES DE SÚMULA

def opcao_listar_sumulas():
    mostrar_registros(listar_sumulas())


def opcao_buscar_sumula():
    id_sumula = ler_inteiro_positivo("ID da súmula: ")

    mostrar_registros(buscar_sumula_por_id(id_sumula))


def opcao_buscar_sumula_partida():
    id_partida = ler_inteiro_positivo("ID da partida: ")

    mostrar_registros(buscar_sumula_por_partida(id_partida))


def ler_dados_sumula(id_sumula_atual=None):
    relatorio = input(
        "Relatório do árbitro (Enter para deixar sem relatório): "
    ).strip()

    if relatorio == "":
        relatorio = None

    publico = ler_inteiro_nao_negativo("Público pagante: ")
    renda = ler_valor_monetario("Renda total: ")

    print("\nPartidas disponíveis:")
    mostrar_registros(listar_partidas())

    id_partida = ler_inteiro_positivo("ID da partida: ")

    if not buscar_partida_por_id(id_partida):
        raise ValueError("Partida não encontrada.")

    sumulas = buscar_sumula_por_partida(id_partida)

    if sumulas:
        id_existente = sumulas[0][0]

        if id_existente != id_sumula_atual:
            raise ValueError("Esta partida já possui uma súmula.")

    return relatorio, publico, renda, id_partida


def opcao_inserir_sumula():
    dados = ler_dados_sumula()

    id_criado = inserir_sumula(*dados)

    if id_criado is not None:
        print(f"Súmula cadastrada com sucesso. ID: {id_criado}")
    else:
        print("Não foi possível cadastrar a súmula.")


def opcao_atualizar_sumula():
    id_sumula = ler_inteiro_positivo("ID da súmula: ")

    sumulas = buscar_sumula_por_id(id_sumula)

    if not sumulas:
        print("Nenhuma súmula encontrada.")
        return

    mostrar_registros(sumulas)

    print("\nInforme todos os valores que a súmula deverá ter.")
    print("Deixar o relatório vazio removerá o relatório atual.")

    dados = ler_dados_sumula(id_sumula)

    atualizado = atualizar_sumula(id_sumula, *dados)

    if atualizado:
        print("Súmula atualizada com sucesso.")
    else:
        print("Nenhuma alteração realizada.")

def opcao_remover_sumula():
    id_sumula = ler_inteiro_positivo("ID da súmula: ")

    sumulas = buscar_sumula_por_id(id_sumula)

    if not sumulas:
        print("Nenhuma súmula encontrada.")
        return

    mostrar_registros(sumulas)

    confirmacao = input("Confirma a exclusão? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    if remover_sumula(id_sumula):
        print("Súmula removida com sucesso.")
    else:
        print("Não foi possível remover a súmula.")


# OPERAÇÕES DE ESCALAÇÃO

def opcao_listar_escalacoes():
    mostrar_registros(listar_escalacoes())


def opcao_buscar_escalacao():
    id_escalacao = ler_inteiro_positivo("ID da escalação: ")

    mostrar_registros(buscar_escalacao_por_id(id_escalacao))


def opcao_buscar_escalacoes_partida():
    id_partida = ler_inteiro_positivo("ID da partida: ")

    mostrar_registros(buscar_escalacoes_por_partida(id_partida))


def ler_dados_escalacao():
    print("\nPartidas disponíveis:")
    mostrar_registros(listar_partidas())

    id_partida = ler_inteiro_positivo("ID da partida: ")

    partidas = buscar_partida_por_id(id_partida)

    if not partidas:
        raise ValueError("Partida não encontrada.")

    partida = partidas[0]

    id_mandante = partida[3]
    id_visitante = partida[4]

    print("\nJogadores da equipe mandante:")
    mostrar_registros(buscar_jogadores_por_equipe(id_mandante))

    print("\nJogadores da equipe visitante:")
    mostrar_registros(buscar_jogadores_por_equipe(id_visitante))

    id_jogador = ler_inteiro_positivo("ID do jogador: ")

    jogadores = buscar_jogador_por_id(id_jogador)

    if not jogadores:
        raise ValueError("Jogador não encontrado.")

    jogador = jogadores[0]
    id_equipe = jogador[5]

    if id_equipe not in (id_mandante, id_visitante):
        raise ValueError(
            "O jogador não pertence a uma das equipes da partida."
        )

    titular = ler_inteiro_nao_negativo(
        "Titular? (1 = sim, 0 = não): "
    )

    if titular not in (0, 1):
        raise ValueError("Informe 1 para titular ou 0 para reserva.")

    minutos = ler_inteiro_nao_negativo("Minutos jogados: ")

    if minutos > 130:
        raise ValueError("Os minutos devem estar entre 0 e 130.")

    gols = ler_inteiro_nao_negativo("Gols marcados: ")
    cartoes = ler_inteiro_nao_negativo("Cartões tomados: ")

    return (
        id_partida,
        id_jogador,
        titular,
        minutos,
        gols,
        cartoes
    )


def opcao_inserir_escalacao():
    dados = ler_dados_escalacao()

    id_criado = inserir_escalacao(*dados)

    if id_criado is not None:
        print(f"Escalação cadastrada com sucesso. ID: {id_criado}")
    else:
        print("Não foi possível cadastrar a escalação.")


def opcao_atualizar_escalacao():
    id_escalacao = ler_inteiro_positivo("ID da escalação: ")

    escalacoes = buscar_escalacao_por_id(id_escalacao)

    if not escalacoes:
        print("Nenhuma escalação encontrada.")
        return

    mostrar_registros(escalacoes)

    print("\nInforme todos os valores que a escalação deverá ter.")

    dados = ler_dados_escalacao()

    atualizado = atualizar_escalacao(id_escalacao, *dados)

    if atualizado:
        print("Escalação atualizada com sucesso.")
    else:
        print("Nenhuma alteração realizada.")


def opcao_remover_escalacao():
    id_escalacao = ler_inteiro_positivo("ID da escalação: ")

    escalacoes = buscar_escalacao_por_id(id_escalacao)

    if not escalacoes:
        print("Nenhuma escalação encontrada.")
        return

    mostrar_registros(escalacoes)

    confirmacao = input("Confirma a exclusão? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    if remover_escalacao(id_escalacao):
        print("Escalação removida com sucesso.")
    else:
        print("Não foi possível remover a escalação.")

# CONSULTAS COM JOIN

def opcao_consultar_partidas_sumulas():
    print("\nRELAÇÃO 1:1 — PARTIDAS E SÚMULAS")
    print("Partida | Data/hora | Relatório | Público | Renda")

    mostrar_registros(consultar_partidas_sumulas())


def opcao_consultar_equipes_jogadores():
    print("\nRELAÇÃO 1:N — EQUIPES E JOGADORES")
    print("Equipe | Jogador | Posição | Camisa")

    mostrar_registros(consultar_equipes_jogadores())


def opcao_consultar_jogadores_partidas():
    print("\nRELAÇÃO N:M — JOGADORES NAS PARTIDAS")
    print(
        "Partida | Data/hora | Jogador | Equipe | "
        "Titular | Minutos | Gols | Cartões"
    )

    mostrar_registros(consultar_jogadores_partidas())

# MENUS

MENU_ESTADIOS = """
===== GERENCIAR ESTÁDIOS =====
1 - Listar estádios
2 - Buscar por ID
3 - Cadastrar estádio
4 - Atualizar capacidade
5 - Excluir estádio por ID
0 - Voltar
"""

ACOES_ESTADIOS = {
    "1": opcao_listar_estadios,
    "2": opcao_buscar_estadio,
    "3": opcao_inserir_estadio,
    "4": opcao_atualizar_estadio,
    "5": opcao_remover_estadio
}


MENU_EQUIPES = """
===== GERENCIAR EQUIPES =====
1 - Listar equipes
2 - Buscar por ID
3 - Buscar por nome
4 - Cadastrar equipe
5 - Atualizar equipe
6 - Excluir equipe por ID
0 - Voltar
"""

ACOES_EQUIPES = {
    "1": opcao_listar_equipes,
    "2": opcao_buscar_equipe_id,
    "3": opcao_buscar_equipe_nome,
    "4": opcao_inserir_equipe,
    "5": opcao_atualizar_equipe,
    "6": opcao_remover_equipe
}


MENU_JOGADORES = """
===== GERENCIAR JOGADORES =====
1 - Listar jogadores
2 - Buscar por ID
3 - Buscar por equipe
4 - Cadastrar jogador
5 - Atualizar jogador
6 - Excluir jogador por ID
0 - Voltar
"""

ACOES_JOGADORES = {
    "1": opcao_listar_jogadores,
    "2": opcao_buscar_jogador,
    "3": opcao_buscar_jogadores_equipe,
    "4": opcao_inserir_jogador,
    "5": opcao_atualizar_jogador,
    "6": opcao_remover_jogador
}


MENU_PARTIDAS = """
===== GERENCIAR PARTIDAS =====
1 - Listar partidas
2 - Buscar por ID
3 - Buscar por rodada
4 - Cadastrar partida
5 - Atualizar partida
6 - Excluir partida por ID
0 - Voltar
"""

ACOES_PARTIDAS = {
    "1": opcao_listar_partidas,
    "2": opcao_buscar_partida,
    "3": opcao_buscar_partidas_rodada,
    "4": opcao_inserir_partida,
    "5": opcao_atualizar_partida,
    "6": opcao_remover_partida
}

MENU_SUMULAS = """
===== GERENCIAR SÚMULAS =====
1 - Listar súmulas
2 - Buscar por ID
3 - Buscar por partida
4 - Cadastrar súmula
5 - Atualizar súmula
6 - Excluir súmula por ID
0 - Voltar
"""

ACOES_SUMULAS = {
    "1": opcao_listar_sumulas,
    "2": opcao_buscar_sumula,
    "3": opcao_buscar_sumula_partida,
    "4": opcao_inserir_sumula,
    "5": opcao_atualizar_sumula,
    "6": opcao_remover_sumula
}

MENU_ESCALACOES = """
===== GERENCIAR ESCALAÇÕES =====
1 - Listar escalações
2 - Buscar por ID
3 - Buscar por partida
4 - Cadastrar escalação
5 - Atualizar escalação
6 - Excluir escalação por ID
0 - Voltar
"""

ACOES_ESCALACOES = {
    "1": opcao_listar_escalacoes,
    "2": opcao_buscar_escalacao,
    "3": opcao_buscar_escalacoes_partida,
    "4": opcao_inserir_escalacao,
    "5": opcao_atualizar_escalacao,
    "6": opcao_remover_escalacao
}

MENU_CONSULTAS = """
===== CONSULTAS COM JOIN =====
1 - Partidas e súmulas (1:1)
2 - Equipes e jogadores (1:N)
3 - Jogadores nas partidas (N:M)
0 - Voltar
"""

ACOES_CONSULTAS = {
    "1": opcao_consultar_partidas_sumulas,
    "2": opcao_consultar_equipes_jogadores,
    "3": opcao_consultar_jogadores_partidas
}


def menu_consultas():
    executar_menu(MENU_CONSULTAS, ACOES_CONSULTAS)

def menu_escalacoes():
    executar_menu(MENU_ESCALACOES, ACOES_ESCALACOES)

def menu_sumulas():
    executar_menu(MENU_SUMULAS, ACOES_SUMULAS)

def menu_partidas():
    executar_menu(MENU_PARTIDAS, ACOES_PARTIDAS)

def menu_jogadores():
    executar_menu(MENU_JOGADORES, ACOES_JOGADORES)

def executar_menu(menu, acoes):
    while True:
        print(menu)

        escolha = input("Escolha uma opção: ").strip()

        if escolha == "0":
            return

        acao = acoes.get(escolha)

        if acao is None:
            print("Opção inválida.")
        else:
            try:
                acao()
            except ValueError as e:
                print(f"Entrada inválida: {e}")


def menu_estadios():
    executar_menu(MENU_ESTADIOS, ACOES_ESTADIOS)


def menu_equipes():
    executar_menu(MENU_EQUIPES, ACOES_EQUIPES)


MENU_PRINCIPAL = """
===== CAMPEONATO DE FUTEBOL =====
1 - Gerenciar estádios
2 - Gerenciar equipes
3 - Gerenciar jogadores
4 - Gerenciar partidas
5 - Gerenciar súmulas
6 - Gerenciar escalações
7 - Consultas com JOIN
0 - Sair
"""

ACOES_PRINCIPAIS = {
    "1": menu_estadios,
    "2": menu_equipes,
    "3": menu_jogadores,
    "4": menu_partidas,
    "5": menu_sumulas,
    "6": menu_escalacoes,
    "7": menu_consultas
}

def main():
    executar_menu(MENU_PRINCIPAL, ACOES_PRINCIPAIS)


if __name__ == "__main__":
    main()