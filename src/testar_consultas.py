
from armazenamento import armazenar_dados

from consultas import (
    normalizar,
    valores_iguais,
    buscar_linear,
    filtrar_por_campos,
    filtrar_por_intervalo,
    comparar_valores,
    ordenar_por_campo,
    ordenar_municipios,
    busca_binaria_municipio
)


# CARREGAR OS DADOS REAIS
dados = armazenar_dados("dados/focos_ma_2025.csv")

print("Total de registros carregados:", len(dados))


# 1. TESTAR NORMALIZAÇÃO
assert normalizar(" Maranhão ") == "maranhão"
print("1. Normalização: OK")


# 2. TESTAR COMPARAÇÃO DE VALORES
assert valores_iguais(1, 1.0)
assert valores_iguais("1", 1)
print("2. Comparação de valores: OK")


# 3. TESTAR BUSCA LINEAR
resultado = buscar_linear(
    dados,
    "Municipio",
    "SANTA LUZIA DO PARUÁ"
)

assert len(resultado) > 0

for registro in resultado:
    assert normalizar(registro["Municipio"]) == "santa luzia do paruá"

print("3. Busca linear: OK")
print("Registros encontrados:", len(resultado))


# 4. TESTAR FILTRO POR CAMPOS
filtros = {
    "Estado": "MARANHÃO",
    "Bioma": "Amazônia"
}

resultado = filtrar_por_campos(dados, filtros)

assert len(resultado) > 0

for registro in resultado:
    assert registro["Estado"] == "MARANHÃO"
    assert normalizar(registro["Bioma"]) == "amazônia"

print("4. Filtro por campos: OK")
print("Registros encontrados:", len(resultado))


# 5. TESTAR FILTRO POR INTERVALO
resultado = filtrar_por_intervalo(
    dados,
    "FRP",
    10,
    50
)

assert len(resultado) > 0

for registro in resultado:
    assert registro["FRP"] is not None
    assert 10 <= registro["FRP"] <= 50

print("5. Filtro por intervalo: OK")
print("Registros encontrados:", len(resultado))


# 6. TESTAR COMPARAÇÃO PARA ORDENAÇÃO
assert comparar_valores(2, 3, True)
assert comparar_valores(4, 3, False)
assert comparar_valores(3, None, True)

print("6. Comparação para ordenação: OK")


# 7. TESTAR ORDENAÇÃO POR CAMPO
# Utilizamos apenas 100 registros para evitar
# o alto custo do Selection Sort em toda a base.
amostra = dados[:100]

ordenados = ordenar_por_campo(amostra, "FRP")

assert len(ordenados) == len(amostra)

valores = []

for registro in ordenados:
    valores.append(registro["FRP"])

for i in range(len(valores) - 1):

    atual = valores[i]
    proximo = valores[i + 1]

    if atual is None:
        assert proximo is None

    elif proximo is not None:
        assert atual <= proximo

print("7. Ordenação por campo: OK")


# 8. TESTAR ORDENAÇÃO DE MUNICÍPIOS
municipios = ["caxias", "açailândia", "imperatriz"]

ordenados = ordenar_municipios(municipios)

assert ordenados == ["açailândia", "caxias", "imperatriz"]

print("8. Ordenação de municípios: OK")


# 9. TESTAR BUSCA BINÁRIA
resultado = busca_binaria_municipio(
    dados,
    "SANTA LUZIA DO PARUÁ"
)

assert len(resultado) > 0

for registro in resultado:
    assert normalizar(registro["Municipio"]) == "santa luzia do paruá"

print("9. Busca binária: OK")
print("Registros encontrados:", len(resultado))


# 10. TESTAR BUSCA POR MUNICÍPIO INEXISTENTE
resultado = busca_binaria_municipio(
    dados,
    "MUNICIPIO_INEXISTENTE"
)

assert len(resultado) == 0

print("10. Município inexistente: OK")


print("\nTODOS OS TESTES FORAM CONCLUÍDOS!")
