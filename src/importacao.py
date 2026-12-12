
def importar_csv(caminho):

    with open(caminho, "r", encoding="utf-8-sig") as arquivo:

        # Lê o cabeçalho e separa os nomes das colunas
        cabecalho = arquivo.readline().strip().split(",")

        registros = []

        # Percorre as linhas restantes do arquivo
        numero_linha = 1

        for linha in arquivo:
            numero_linha += 1

            linha = linha.strip()

            if linha != "":
                valores = linha.split(",")

                # Verifica se a linha possui a quantidade correta de campos
                if len(valores) != len(cabecalho):
                    raise ValueError(
                        f"Erro na linha {numero_linha}: quantidade de campos incorreta."
                    )

                registros.append(valores)

    return cabecalho, registros
