
from estatisticas import (
    calcular_estatisticas,
    contar_por_campo,
    calcular_percentuais,
    encontrar_maiores_frequencias,
    contar_por_mes
)


# 1. SELECIONAR OS MAIORES OU MENORES REGISTROS
def selecionar_ranking(registros, campo, maiores=True, limite=10):

    restantes = []

    # Separar registros que possuem valores válidos
    for registro in registros:

        if campo in registro and registro[campo] is not None:
            restantes.append(registro)

    ranking = []

    # Encontrar um valor por vez
    for i in range(limite):

        if len(restantes) == 0:
            break

        indice_escolhido = 0

        for j in range(1, len(restantes)):

            if maiores:

                if restantes[j][campo] > restantes[indice_escolhido][campo]:
                    indice_escolhido = j

            else:

                if restantes[j][campo] < restantes[indice_escolhido][campo]:
                    indice_escolhido = j

        ranking.append(restantes[indice_escolhido])

        # Remove o registro selecionado para não repeti-lo
        del restantes[indice_escolhido]

    return ranking


# 2. GERAR O RELATÓRIO TXT
def gerar_relatorio(dados, caminho_saida="relatorio_queimadas.txt"):

    linhas = []

    # CABEÇALHO
    linhas.append("=" * 65)
    linhas.append("             DASHBOARD DE QUEIMADAS")
    linhas.append("       RELATÓRIO DE ANÁLISE ESTATÍSTICA")
    linhas.append("              MARANHÃO - 2025")
    linhas.append("=" * 65)

    linhas.append("")
    linhas.append("BASE DE DADOS: focos_ma_2025.csv")
    linhas.append("TOTAL DE REGISTROS: " + str(len(dados)))

    # 3. ESTATÍSTICAS GERAIS
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("1. ESTATÍSTICAS GERAIS")
    linhas.append("=" * 65)

    campos = [
        "FRP",
        "RiscoFogo",
        "Precipitacao",
        "DiaSemChuva"
    ]

    for campo in campos:

        resultado = calcular_estatisticas(dados, campo)

        linhas.append("")
        linhas.append("Campo: " + campo)
        linhas.append("Quantidade de valores válidos: " + str(resultado["quantidade"]))
        linhas.append("Valores ausentes: " + str(resultado["ausentes"]))
        linhas.append("Soma: " + str(round(resultado["soma"], 2)))

        if resultado["quantidade"] > 0:

            linhas.append("Média: " + str(round(resultado["media"], 2)))
            linhas.append("Máximo: " + str(resultado["maximo"]))
            linhas.append("Mínimo: " + str(resultado["minimo"]))

        else:
            linhas.append("Não existem valores válidos.")

    # 4. DISTRIBUIÇÃO POR BIOMA
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("2. DISTRIBUIÇÃO POR BIOMA")
    linhas.append("=" * 65)

    contagens_biomas = contar_por_campo(dados, "Bioma")
    percentuais_biomas = calcular_percentuais(contagens_biomas)

    for bioma in contagens_biomas:

        linhas.append(
            bioma
            + " | Registros: " + str(contagens_biomas[bioma])
            + " | Percentual: " + str(round(percentuais_biomas[bioma], 2)) + "%"
        )

    # 5. DISTRIBUIÇÃO POR MUNICÍPIO
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("3. MUNICÍPIOS COM MAIS REGISTROS")
    linhas.append("=" * 65)

    contagens_municipios = contar_por_campo(dados, "Municipio")
    percentuais_municipios = calcular_percentuais(contagens_municipios)

    maiores_municipios = encontrar_maiores_frequencias(
        contagens_municipios, 10
    )

    posicao = 1

    for municipio, quantidade in maiores_municipios:

        linhas.append(
            str(posicao) + "º - " + municipio
            + " | Registros: " + str(quantidade)
            + " | Percentual: "
            + str(round(percentuais_municipios[municipio], 2)) + "%"
        )

        posicao += 1

    # 6. DISTRIBUIÇÃO MENSAL
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("4. DISTRIBUIÇÃO MENSAL")
    linhas.append("=" * 65)

    contagens_meses = contar_por_mes(dados)
    percentuais_meses = calcular_percentuais(contagens_meses)

    for mes in contagens_meses:

        linhas.append(
            mes
            + " | Registros: " + str(contagens_meses[mes])
            + " | Percentual: " + str(round(percentuais_meses[mes], 2)) + "%"
        )

    # 7. TOP 10 MAIORES VALORES DE FRP
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("5. TOP 10 MAIORES VALORES DE FRP")
    linhas.append("=" * 65)

    maiores_frp = selecionar_ranking(dados, "FRP", True, 10)

    posicao = 1

    for registro in maiores_frp:

        linhas.append(
            str(posicao) + "º | FRP: " + str(registro["FRP"])
            + " | Município: " + registro["Municipio"]
            + " | Data: " + registro["DataHora"]
        )

        posicao += 1

    # 8. TOP 10 MENORES VALORES DE FRP
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("6. TOP 10 MENORES VALORES DE FRP")
    linhas.append("=" * 65)

    menores_frp = selecionar_ranking(dados, "FRP", False, 10)

    posicao = 1

    for registro in menores_frp:

        linhas.append(
            str(posicao) + "º | FRP: " + str(registro["FRP"])
            + " | Município: " + registro["Municipio"]
            + " | Data: " + registro["DataHora"]
        )

        posicao += 1

    # 9. INSIGHTS DA ANÁLISE
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("7. PRINCIPAIS DESCOBERTAS")
    linhas.append("=" * 65)

    # Bioma com mais registros
    maior_bioma = None
    maior_quantidade_bioma = 0

    for bioma in contagens_biomas:

        if contagens_biomas[bioma] > maior_quantidade_bioma:
            maior_quantidade_bioma = contagens_biomas[bioma]
            maior_bioma = bioma

    if maior_bioma is not None:

        linhas.append(
            "Bioma com mais registros: " + maior_bioma
            + " (" + str(maior_quantidade_bioma) + " registros)."
        )

        linhas.append(
            "Participação: "
            + str(round(percentuais_biomas[maior_bioma], 2)) + "%."
        )

    # Município com mais registros
    if len(maiores_municipios) > 0:

        municipio = maiores_municipios[0][0]
        quantidade = maiores_municipios[0][1]

        linhas.append(
            "Município com mais registros: "
            + municipio + " (" + str(quantidade) + " registros)."
        )

    # Mês com mais registros
    maior_mes = None
    maior_quantidade_mes = 0

    for mes in contagens_meses:

        if contagens_meses[mes] > maior_quantidade_mes:
            maior_quantidade_mes = contagens_meses[mes]
            maior_mes = mes

    if maior_mes is not None:

        linhas.append(
            "Mês com mais registros: " + maior_mes
            + " (" + str(maior_quantidade_mes) + " registros)."
        )

    # Concentração de registros entre agosto e novembro
    meses_concentracao = [
        "Agosto", "Setembro", "Outubro", "Novembro"
    ]

    total_periodo = 0
    total_meses = 0

    for mes in contagens_meses:
        total_meses += contagens_meses[mes]

    for mes in meses_concentracao:
        total_periodo += contagens_meses[mes]

    if total_meses > 0:

        percentual_periodo = (total_periodo / total_meses) * 100

        linhas.append(
            "Registros entre agosto e novembro: "
            + str(total_periodo)
            + " (" + str(round(percentual_periodo, 2)) + "% do total)."
        )

    # Média e máximo de FRP
    estatisticas_frp = calcular_estatisticas(dados, "FRP")

    if estatisticas_frp["quantidade"] > 0:

        linhas.append(
            "Média de FRP: "
            + str(round(estatisticas_frp["media"], 2)) + "."
        )

        linhas.append(
            "Maior valor de FRP registrado: "
            + str(estatisticas_frp["maximo"]) + "."
        )

    # FINAL DO RELATÓRIO
    linhas.append("")
    linhas.append("=" * 65)
    linhas.append("FIM DO RELATÓRIO")
    linhas.append("Dashboard de Queimadas - Maranhão - 2025")
    linhas.append("=" * 65)

    # CRIAR O ARQUIVO
    with open(caminho_saida, "w", encoding="utf-8") as arquivo:

        for linha in linhas:
            arquivo.write(linha + "\n")

    return caminho_saida
