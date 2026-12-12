
from importacao import importar_csv

CAMPOS_NUMERICOS = [
    "DiaSemChuva",
    "Precipitacao",
    "RiscoFogo",
    "FRP",
    "Latitude",
    "Longitude"
]

def armazenar_dados(caminho):
    cabecalho, registros = importar_csv(caminho)

    dados = []

    for registro in registros:
        dicionario = dict(zip(cabecalho, registro))

        for campo in CAMPOS_NUMERICOS:
            valor = dicionario[campo].strip()

            if valor == "" or (campo in ["DiaSemChuva", "RiscoFogo"] and valor == "-999.0"):
                dicionario[campo] = None

            elif campo == "DiaSemChuva":
                dicionario[campo] = int(float(valor))

            else:
                dicionario[campo] = float(valor)

        dados.append(dicionario)

    return dados


if __name__ == "__main__":
    caminho = "dados/focos_ma_2025.csv"

    dados = armazenar_dados(caminho)

    print("Quantidade de registros:", len(dados))
    print("Primeiro registro:", dados[0])
    print("Tipo do risco de fogo:", type(dados[0]["RiscoFogo"]))
