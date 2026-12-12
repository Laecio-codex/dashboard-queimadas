
from importacao import importar_csv


def armazenar_dados(caminho):

    cabecalho, registros = importar_csv(caminho)

    dados = []

    campos_numericos = [
        "DiaSemChuva",
        "Precipitacao",
        "RiscoFogo",
        "FRP",
        "Latitude",
        "Longitude"
    ]

    for registro in registros:

        dicionario = {}

        for i in range(len(cabecalho)):

            campo = cabecalho[i]
            valor = registro[i].strip()

            if campo in campos_numericos:

                # Trata valores ausentes
                if valor == "" or (
                    (campo == "DiaSemChuva" or campo == "RiscoFogo")
                    and valor == "-999.0"
                ):
                    dicionario[campo] = None

                # Converte dias sem chuva para inteiro
                elif campo == "DiaSemChuva":
                    dicionario[campo] = int(float(valor))

                # Converte os demais campos numéricos
                else:
                    dicionario[campo] = float(valor)

            else:
                dicionario[campo] = valor

        dados.append(dicionario)

    return dados


if __name__ == "__main__":

    caminho = "dados/focos_ma_2025.csv"

    dados = armazenar_dados(caminho)

    print("Quantidade de registros:", len(dados))

    print("Primeiro registro:", dados[0] if len(dados) > 0 else "Nenhum registro")

    if len(dados) > 0:
        print("Tipo do risco de fogo:", type(dados[0]["RiscoFogo"]))
