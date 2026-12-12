
# 1. ESTATÍSTICAS NUMÉRICAS
def calcular_estatisticas(registros, campo):

    soma = 0
    quantidade = 0
    maximo = None
    minimo = None
    ausentes = 0

    for registro in registros:

        if campo not in registro:
            ausentes += 1
            continue

        valor = registro[campo]

        # Ignora valores ausentes ou que não sejam numéricos
        if valor is None or not isinstance(valor, (int, float)):
            ausentes += 1
            continue

        soma += valor
        quantidade += 1

        if maximo is None or valor > maximo:
            maximo = valor

        if minimo is None or valor < minimo:
            minimo = valor

    if quantidade > 0:
        media = soma / quantidade
    else:
        media = None

    return {
        "soma": soma,
        "media": media,
        "maximo": maximo,
        "minimo": minimo,
        "quantidade": quantidade,
        "ausentes": ausentes
    }


# 2. CONTAR REGISTROS POR CAMPO
def contar_por_campo(registros, campo):

    contagens = {}

    for registro in registros:

        if campo not in registro:
            continue

        valor = registro[campo]

        if valor is None or str(valor).strip() == "":
            continue

        if valor in contagens:
            contagens[valor] += 1
        else:
            contagens[valor] = 1

    return contagens


# 3. CALCULAR PERCENTUAIS
def calcular_percentuais(contagens):

    percentuais = {}
    total = 0

    # Calcula o total de registros válidos
    for categoria in contagens:
        total += contagens[categoria]

    if total == 0:
        return percentuais

    # Calcula o percentual de cada categoria
    for categoria in contagens:

        quantidade = contagens[categoria]

        percentual = (quantidade / total) * 100

        percentuais[categoria] = percentual

    return percentuais


# 4. ENCONTRAR A CATEGORIA COM MAIS REGISTROS
def encontrar_maior_frequencia(contagens):

    maior_categoria = None
    maior_quantidade = 0

    for categoria in contagens:

        quantidade = contagens[categoria]

        if quantidade > maior_quantidade:
            maior_quantidade = quantidade
            maior_categoria = categoria

    return maior_categoria, maior_quantidade


# 5. ENCONTRAR AS CINCO CATEGORIAS COM MAIS REGISTROS
def encontrar_maiores_frequencias(contagens, limite=5):

    restantes = contagens.copy()
    maiores = []

    for i in range(limite):

        maior_categoria = None
        maior_quantidade = 0

        for categoria in restantes:

            if restantes[categoria] > maior_quantidade:
                maior_quantidade = restantes[categoria]
                maior_categoria = categoria

        if maior_categoria is None:
            break

        maiores.append((maior_categoria, maior_quantidade))

        del restantes[maior_categoria]

    return maiores


# 6. CONTAR REGISTROS POR MÊS
def contar_por_mes(registros):

    meses = {
        "Janeiro": 0,
        "Fevereiro": 0,
        "Março": 0,
        "Abril": 0,
        "Maio": 0,
        "Junho": 0,
        "Julho": 0,
        "Agosto": 0,
        "Setembro": 0,
        "Outubro": 0,
        "Novembro": 0,
        "Dezembro": 0
    }

    numero_para_mes = {
        "01": "Janeiro",
        "02": "Fevereiro",
        "03": "Março",
        "04": "Abril",
        "05": "Maio",
        "06": "Junho",
        "07": "Julho",
        "08": "Agosto",
        "09": "Setembro",
        "10": "Outubro",
        "11": "Novembro",
        "12": "Dezembro"
    }

    for registro in registros:

        if "DataHora" not in registro:
            continue

        data = registro["DataHora"]

        # O mês está nas posições 5 e 6 da data YYYY/MM/DD
        if isinstance(data, str) and len(data) >= 7:

            numero_mes = data[5:7]

            if numero_mes in numero_para_mes:

                nome_mes = numero_para_mes[numero_mes]

                meses[nome_mes] += 1

    return meses


# 7. EXECUÇÃO E APRESENTAÇÃO DAS ESTATÍSTICAS
if __name__ == "__main__":

    from armazenamento import armazenar_dados

    dados = armazenar_dados("dados/focos_ma_2025.csv")

    print("TOTAL DE REGISTROS:", len(dados))

    # ESTATÍSTICAS NUMÉRICAS
    print("\n===== ESTATÍSTICAS NUMÉRICAS =====")

    campos_numericos = [
        "FRP",
        "RiscoFogo",
        "Precipitacao",
        "DiaSemChuva"
    ]

    for campo in campos_numericos:

        resultado = calcular_estatisticas(dados, campo)

        print("\nCampo:", campo)
        print("Quantidade de valores válidos:", resultado["quantidade"])
        print("Valores ausentes:", resultado["ausentes"])
        print("Soma:", round(resultado["soma"], 2))

        if resultado["media"] is not None:
            print("Média:", round(resultado["media"], 2))
            print("Máximo:", resultado["maximo"])
            print("Mínimo:", resultado["minimo"])

        else:
            print("Não existem valores válidos para calcular.")


    # DISTRIBUIÇÃO POR BIOMA
    print("\n===== DISTRIBUIÇÃO POR BIOMA =====")

    contagens_biomas = contar_por_campo(dados, "Bioma")
    percentuais_biomas = calcular_percentuais(contagens_biomas)

    for bioma in contagens_biomas:

        print(
            bioma,
            "- Registros:", contagens_biomas[bioma],
            "- Percentual:", round(percentuais_biomas[bioma], 2), "%"
        )


    # MUNICÍPIO COM MAIS REGISTROS
    print("\n===== MUNICÍPIOS =====")

    contagens_municipios = contar_por_campo(dados, "Municipio")

    maiores_municipios = encontrar_maiores_frequencias(
        contagens_municipios
    )

    posicao = 1

    for municipio, quantidade in maiores_municipios:

        print(
            posicao, "º -", municipio,
            "- Registros:", quantidade
        )

        posicao += 1


    # DISTRIBUIÇÃO POR MÊS
    print("\n===== DISTRIBUIÇÃO POR MÊS =====")

    contagens_meses = contar_por_mes(dados)

    for mes in contagens_meses:

        print(mes, ":", contagens_meses[mes])
