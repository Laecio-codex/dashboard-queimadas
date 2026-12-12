
def normalizar(valor):
    return str(valor).strip().lower()


# COMPARAR VALORES PARA FILTROS
def valores_iguais(valor1, valor2):

    if valor1 is None or valor2 is None:
        return valor1 is None and valor2 is None

    # Compara numericamente quando os valores representam números
    try:
        numero1 = float(valor1)
        numero2 = float(valor2)

        return numero1 == numero2

    except (ValueError, TypeError):
        return normalizar(valor1) == normalizar(valor2)


# 1. BUSCA LINEAR
def buscar_linear(registros, campo, valor):
    encontrados = []

    for registro in registros:
        if campo in registro:
            if valores_iguais(registro[campo], valor):
                encontrados.append(registro)

    return encontrados


# 2. FILTRAR POR CAMPOS
def filtrar_por_campos(registros, filtros):
    resultado = []

    for registro in registros:
        atende_a_todos = True

        for campo in filtros:
            if campo not in registro:
                atende_a_todos = False
                break

            if not valores_iguais(registro[campo], filtros[campo]):
                atende_a_todos = False
                break

        if atende_a_todos:
            resultado.append(registro)

    return resultado


# 3. FILTRAR POR INTERVALO NUMÉRICO
def filtrar_por_intervalo(registros, campo, minimo, maximo):
    resultado = []

    for registro in registros:
        if campo in registro:
            valor = registro[campo]

            if valor is not None:
                try:
                    valor = float(valor)
                except (ValueError, TypeError):
                    continue

                if minimo <= valor <= maximo:
                    resultado.append(registro)

    return resultado


# 4. COMPARAR VALORES PARA ORDENAÇÃO
def comparar_valores(valor_atual, valor_escolhido, crescente):

    # Valores ausentes ficam no final da lista
    if valor_atual is None:
        return False

    if valor_escolhido is None:
        return True

    # Comparação numérica
    if isinstance(valor_atual, (int, float)) and isinstance(
        valor_escolhido, (int, float)
    ):
        if crescente:
            return valor_atual < valor_escolhido

        return valor_atual > valor_escolhido

    # Comparação de textos
    valor_atual = normalizar(valor_atual)
    valor_escolhido = normalizar(valor_escolhido)

    if crescente:
        return valor_atual < valor_escolhido

    return valor_atual > valor_escolhido


# 5. ORDENAÇÃO MANUAL - SELECTION SORT
def ordenar_por_campo(registros, campo, crescente=True):

    ordenados = registros[:]
    quantidade = len(ordenados)

    if quantidade == 0:
        return []

    # Verifica se o campo existe em todos os registros
    for registro in ordenados:
        if campo not in registro:
            raise ValueError(
                f"O campo '{campo}' não existe em todos os registros."
            )

    for i in range(quantidade - 1):
        indice_escolhido = i

        for j in range(i + 1, quantidade):

            valor_atual = ordenados[j][campo]
            valor_escolhido = ordenados[indice_escolhido][campo]

            if comparar_valores(valor_atual, valor_escolhido, crescente):
                indice_escolhido = j

        temporario = ordenados[i]
        ordenados[i] = ordenados[indice_escolhido]
        ordenados[indice_escolhido] = temporario

    return ordenados


# 6. ORDENAR MUNICÍPIOS
def ordenar_municipios(municipios):
    ordenados = municipios[:]

    for i in range(len(ordenados) - 1):
        menor = i

        for j in range(i + 1, len(ordenados)):
            if ordenados[j] < ordenados[menor]:
                menor = j

        temporario = ordenados[i]
        ordenados[i] = ordenados[menor]
        ordenados[menor] = temporario

    return ordenados


# 7. BUSCA BINÁRIA POR MUNICÍPIO
def busca_binaria_municipio(registros, municipio):

    municipios = []

    # Criar lista de municípios sem repetição
    for registro in registros:

        if "Municipio" not in registro:
            raise ValueError("Registro sem o campo 'Municipio'.")

        nome = normalizar(registro["Municipio"])

        if nome not in municipios:
            municipios.append(nome)

    # Ordenar municípios para realizar a busca binária
    municipios = ordenar_municipios(municipios)

    municipio_procurado = normalizar(municipio)

    inicio = 0
    fim = len(municipios) - 1
    encontrado = False

    # Algoritmo de busca binária
    while inicio <= fim:

        meio = (inicio + fim) // 2

        if municipios[meio] == municipio_procurado:
            encontrado = True
            break

        elif municipios[meio] < municipio_procurado:
            inicio = meio + 1

        else:
            fim = meio - 1

    if not encontrado:
        return []

    # Retornar todos os registros do município
    return buscar_linear(registros, "Municipio", municipio)
