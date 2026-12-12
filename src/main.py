
from armazenamento import armazenar_dados
from relatorio import gerar_relatorio

from consultas import (
    buscar_linear,
    filtrar_por_campos,
    filtrar_por_intervalo,
    ordenar_por_campo,
    busca_binaria_municipio
)

from estatisticas import (
    calcular_estatisticas,
    contar_por_campo,
    calcular_percentuais,
    encontrar_maiores_frequencias,
    contar_por_mes
)


# MOSTRAR REGISTROS ENCONTRADOS
def mostrar_registros(registros):

    if len(registros) == 0:
        print("\nNenhum registro encontrado.")
        return

    print("\nQuantidade de registros encontrados:", len(registros))

    # Mostra no máximo 10 registros para não sobrecarregar o terminal
    for i in range(len(registros)):

        if i == 10:
            print("\nExibindo apenas os 10 primeiros registros.")
            break

        registro = registros[i]

        print("\nData:", registro["DataHora"])
        print("Município:", registro["Municipio"])
        print("Bioma:", registro["Bioma"])
        print("FRP:", registro["FRP"])
        print("Risco de fogo:", registro["RiscoFogo"])


# 1. BUSCAR MUNICÍPIO POR BUSCA LINEAR
def opcao_busca_linear(dados):

    municipio = input("\nDigite o município: ")

    resultado = buscar_linear(dados, "Municipio", municipio)

    mostrar_registros(resultado)


# 2. BUSCAR MUNICÍPIO POR BUSCA BINÁRIA
def opcao_busca_binaria(dados):

    municipio = input("\nDigite o município: ")

    resultado = busca_binaria_municipio(dados, municipio)

    mostrar_registros(resultado)


# 3. FILTRAR POR BIOMA
def opcao_filtrar_bioma(dados):

    bioma = input("\nDigite o bioma: ")

    filtros = {
        "Bioma": bioma
    }

    resultado = filtrar_por_campos(dados, filtros)

    mostrar_registros(resultado)


# 4. FILTRAR POR INTERVALO DE FRP
def opcao_filtrar_frp(dados):

    try:
        minimo = float(input("\nDigite o FRP mínimo: "))
        maximo = float(input("Digite o FRP máximo: "))

        if minimo > maximo:
            print("\nO valor mínimo não pode ser maior que o máximo.")
            return

        resultado = filtrar_por_intervalo(
            dados, "FRP", minimo, maximo
        )

        mostrar_registros(resultado)

    except ValueError:
        print("\nDigite valores numéricos válidos.")


# 5. CALCULAR ESTATÍSTICAS DE UM CAMPO
def opcao_estatisticas(dados):

    print("\nCampos disponíveis:")
    print("1 - FRP")
    print("2 - RiscoFogo")
    print("3 - Precipitacao")
    print("4 - DiaSemChuva")

    campos = {
        "1": "FRP",
        "2": "RiscoFogo",
        "3": "Precipitacao",
        "4": "DiaSemChuva"
    }

    opcao = input("\nEscolha um campo: ")

    if opcao not in campos:
        print("\nOpção inválida.")
        return

    campo = campos[opcao]

    resultado = calcular_estatisticas(dados, campo)

    print("\n===== ESTATÍSTICAS:", campo, "=====")
    print("Quantidade de valores válidos:", resultado["quantidade"])
    print("Valores ausentes:", resultado["ausentes"])
    print("Soma:", round(resultado["soma"], 2))
    print("Média:", round(resultado["media"], 2))
    print("Máximo:", resultado["maximo"])
    print("Mínimo:", resultado["minimo"])


# 6. DISTRIBUIÇÃO POR BIOMA
def opcao_distribuicao_biomas(dados):

    contagens = contar_por_campo(dados, "Bioma")
    percentuais = calcular_percentuais(contagens)

    print("\n===== DISTRIBUIÇÃO POR BIOMA =====")

    for bioma in contagens:

        print(
            bioma,
            "- Registros:", contagens[bioma],
            "- Percentual:", round(percentuais[bioma], 2), "%"
        )


# 7. CINCO MUNICÍPIOS COM MAIS REGISTROS
def opcao_maiores_municipios(dados):

    contagens = contar_por_campo(dados, "Municipio")

    maiores = encontrar_maiores_frequencias(contagens)

    print("\n===== CINCO MUNICÍPIOS COM MAIS REGISTROS =====")

    posicao = 1

    for municipio, quantidade in maiores:

        print(posicao, "º -", municipio, "- Registros:", quantidade)

        posicao += 1


# 8. DISTRIBUIÇÃO POR MÊS
def opcao_distribuicao_meses(dados):

    meses = contar_por_mes(dados)

    print("\n===== DISTRIBUIÇÃO POR MÊS =====")

    for mes in meses:
        print(mes, ":", meses[mes], "registros")


# 9. ORDENAR REGISTROS DE UM MUNICÍPIO POR FRP
def opcao_ordenar_municipio(dados):

    municipio = input("\nDigite o município: ")

    resultado = buscar_linear(dados, "Municipio", municipio)

    if len(resultado) == 0:
        print("\nNenhum registro encontrado.")
        return

    ordenados = ordenar_por_campo(
        resultado, "FRP", crescente=False
    )

    print("\n===== REGISTROS ORDENADOS POR FRP =====")

    mostrar_registros(ordenados)


# FUNÇÃO PRINCIPAL
def main():

    caminho = "dados/focos_ma_2025.csv"

    try:
        dados = armazenar_dados(caminho)

    except FileNotFoundError:
        print("Erro: arquivo CSV não encontrado.")
        return

    print("======================================")
    print("       DASHBOARD DE QUEIMADAS")
    print("======================================")
    print("Dados carregados:", len(dados), "registros")

    while True:

        print("\n========== MENU PRINCIPAL ==========")
        print("1 - Buscar município (busca linear)")
        print("2 - Buscar município (busca binária)")
        print("3 - Filtrar por bioma")
        print("4 - Filtrar por intervalo de FRP")
        print("5 - Consultar estatísticas numéricas")
        print("6 - Distribuição por bioma")
        print("7 - Cinco municípios com mais registros")
        print("8 - Distribuição por mês")
        print("9 - Ordenar registros de um município por FRP")
        print("10 - Gerar relatório TXT")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            opcao_busca_linear(dados)

        elif opcao == "2":
            opcao_busca_binaria(dados)

        elif opcao == "3":
            opcao_filtrar_bioma(dados)

        elif opcao == "4":
            opcao_filtrar_frp(dados)

        elif opcao == "5":
            opcao_estatisticas(dados)

        elif opcao == "6":
            opcao_distribuicao_biomas(dados)

        elif opcao == "7":
            opcao_maiores_municipios(dados)

        elif opcao == "8":
            opcao_distribuicao_meses(dados)

        elif opcao == "9":
            opcao_ordenar_municipio(dados)

        elif opcao == "10":
            try:
                caminho = gerar_relatorio(dados)

                print("\nRelatório gerado com sucesso!")
                print("Arquivo:", caminho)

            except OSError as erro:
                print("\nNão foi possível gerar o relatório:", erro)

        elif opcao == "0":
            print("\nEncerrando o Dashboard. Até mais!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")



# INICIAR O PROGRAMA
if __name__ == "__main__":
    main()
