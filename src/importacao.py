
import csv

def importar_csv(caminho):
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.reader(arquivo)

        cabecalho = next(leitor, None)

        if cabecalho is None:
            raise ValueError("O arquivo CSV está vazio.")

        registros = list(leitor)

    return cabecalho, registros


if __name__ == "__main__":
    caminho = "dados/focos_ma_2025.csv"

    cabecalho, registros = importar_csv(caminho)

    print("Colunas:", cabecalho)
    print("Quantidade de registros:", len(registros))
    print("Primeiro registro:", registros[0] if registros else "Nenhum registro encontrado")
